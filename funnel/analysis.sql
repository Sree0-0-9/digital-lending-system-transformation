-- A case enters the next stage only on a valid event at or after the preceding one.
-- Use a common 30-day window and retain only fully observed starting cohorts.
WITH starts AS (
 SELECT case_id,channel,MIN(at_min) AS t0 FROM events
 WHERE event='start' GROUP BY case_id,channel HAVING MIN(at_min)<=120*1440-43200
), docs AS (
 SELECT s.*,MIN(e.at_min) AS t1 FROM starts s LEFT JOIN events e
 ON e.case_id=s.case_id AND e.event='documents' AND e.at_min BETWEEN t0 AND t0+43200 GROUP BY s.case_id
), verified AS (
 SELECT s.*,MIN(e.at_min) AS t2 FROM docs s LEFT JOIN events e
 ON e.case_id=s.case_id AND e.event='verified' AND e.at_min BETWEEN t1 AND t0+43200 GROUP BY s.case_id
), review AS (
 SELECT s.*,MIN(e.at_min) AS t3 FROM verified s LEFT JOIN events e
 ON e.case_id=s.case_id AND e.event='acknowledged' AND e.at_min BETWEEN t2 AND t0+43200 GROUP BY s.case_id
), decisions AS (
 SELECT s.*,MIN(e.at_min) AS t4 FROM review s LEFT JOIN events e
 ON e.case_id=s.case_id AND e.event='decision' AND e.at_min BETWEEN t3 AND t0+43200 GROUP BY s.case_id
), approvals AS (
 SELECT s.*,MIN(e.at_min) AS t5 FROM decisions s LEFT JOIN events e
 ON e.case_id=s.case_id AND e.event='approved' AND e.at_min BETWEEN t4 AND t0+43200 GROUP BY s.case_id
)
SELECT s.*,MIN(e.at_min) AS t6 FROM approvals s LEFT JOIN events e
ON e.case_id=s.case_id AND e.event='funded' AND e.at_min BETWEEN t5 AND t0+43200 GROUP BY s.case_id;
