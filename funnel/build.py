"""Independent extension of Harbourline. Each mock application has one channel."""
from pathlib import Path
import numpy as np
import pandas as pd
from report import sql, publish, view, row, card

HERE=Path(__file__).resolve().parent
STAGES=['Started','Documents','Verified','In review','Decision','Approved','Funded']


def simulate():
    rng=np.random.default_rng(904)
    events=[]
    for i in range(6000):
        channel=rng.choice(['Mobile','Desktop','Assisted'],p=[.48,.34,.18])
        at=int(rng.integers(0,115*1440))
        def emit(label):
            events.append((i,channel,at,label))
        emit('start')
        if rng.random()>.64+(.2 if channel!='Mobile' else 0):
            continue
        at+=int(rng.exponential(2520))
        emit('documents')
        if rng.random()<.12:
            emit('documents')
        if rng.random()<.11:
            continue
        at+=int(rng.exponential(540))
        emit('verified')
        if rng.random()<.10:
            emit('timeout')
            at+=int(rng.integers(1,80))
            if rng.random()<.18:
                continue
        at+=1
        emit('acknowledged')
        if rng.random()<.08:
            emit('acknowledged')
        at+=int(rng.exponential(5200))
        if rng.random()<.05:
            continue
        emit('decision')
        if rng.random()<.27:
            emit('declined')
            continue
        emit('approved')
        if rng.random()<.90:
            at+=int(rng.exponential(4400))
            emit('funded')
    return pd.DataFrame(events,columns=['case_id','channel','at_min','event']).query('at_min<=172800')


def main():
    events=simulate()
    f=sql(HERE,events=events)
    assert f.case_id.is_unique and f.t0.max()<=90*1440
    assert len(f)==events.query("event=='start' and at_min<=129600").case_id.nunique()
    assert not set(events.query("event=='declined'").case_id)&set(f[f.t5.notna()].case_id)
    assert (f.t6.dropna()-f.loc[f.t6.notna(),'t0']<=43200).all()
    for k in range(1,7):
        d=f[f[f't{k}'].notna()]
        assert (d[f't{k}']>=d[f't{k-1}']).all()
    views,records=[],[]
    for channel in ['All channels','Mobile','Desktop','Assisted']:
        part=f if channel=='All channels' else f[f.channel==channel]
        totals=[part[f't{k}'].count() for k in range(7)]
        counts=[]
        for j,label in enumerate(STAGES):
            n=totals[j]
            prior=totals[max(0,j-1)]
            hours=(part[f't{j}']-part[f't{max(0,j-1)}'])/60
            counts.append([label,int(n),f'{n/prior:.1%}' if j else 'Start',int(prior-n),
                           f'{hours.median():.1f} h' if j else 'N/A'])
            if channel!='All channels':
                records.append(dict(channel=channel,stage=f'{j+1} {label}',cases=n,prior=prior,
                                    difference=prior-n,starts=totals[0],step_rate=n/prior,overall=n/totals[0]))
        a,b,c,d,e,g,h=totals
        days=(part.t6-part.t0).median()/1440
        views.append(view(channel,'Applications reaching each milestone within 30 days',
            [row(n,int(v)) for n,v in zip(STAGES,totals)],
            [card('Starts',f'{a:,}'),card('Funded',f'{h:,}'),card('Start to funds',f'{h/a:.1%}'),card('Median to funds',f'{days:.1f} days')],
            f'{a-b:,} starts did not reach document submission and {c-d:,} verified cases did not reach review. Separately, {e-g:,} decisions were declines, not avoidable customer exits.',
            ['Milestone','Reached','Step rate','Gap','Median step'],counts,
            'The gap is the count not reaching this stage in time. Medians include only those reaching it. They do not add to the end to end median.'))
    exceptions=events[events.case_id.isin(f.case_id)&(events.event=='timeout')].merge(f[['case_id','t0','t3']],on='case_id')
    exceptions=exceptions[exceptions.at_min<=exceptions.t0+43200]
    exceptions['resolved']=exceptions.t3.notna()
    exceptions['aged']=exceptions.t3.isna()|(exceptions.t3-exceptions.at_min>=15)
    audit=exceptions.groupby('channel',as_index=False).agg(timeouts=('case_id','size'),resolved=('resolved','sum'),aged_or_open=('aged','sum'))
    gap=int(f.t0.count()-f.t1.count())
    publish(HERE,views,pd.DataFrame(records),{'queue_audit':audit},f'{gap:,} before upload',
        'Where do loan applications stop progressing?',
        'Test a mobile document checklist before changing credit rules. Measure successful uploads and the share of handoffs that stay pending.',
        [f'Of 6,000 simulated applications, {len(f):,} have 30 days of follow up by day 120. The other {6000-len(f):,} are excluded, not counted as failures. Time is measured in UTC minutes.',
         'SQL takes the earliest valid event per stage, ignores duplicate retries and enforces ordered milestones. Verification includes all evidence gates. Acknowledged means the FR05 queue reference exists, not that credit was approved.',
         f'FR07 and FR10: of {len(exceptions)} timed out handoffs, {int(exceptions.resolved.sum())} recovered within the window. The audit counts delays of at least 15 minutes or still open at cutoff. It is not a live alert log.',
         'Credit decisions, approvals and funding are synthetic downstream events outside the original prototype. No outcome is a real loan decision. Missing events can also mean pending or incomplete tracking.'],
        'stage','channel',['cases','difference','step_rate','overall'])


if __name__ == '__main__':
    main()
