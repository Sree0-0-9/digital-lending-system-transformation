let
    Raw = File.Contents(SourcePath),
    Rows = Csv.Document(Raw, [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Rows, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"channel", type text}, {"stage", type text}, {"cases", type number}, {"prior", type number}, {"difference", type number}, {"starts", type number}, {"step_rate", type number}, {"overall", type number}}, "en-NZ")
in
    Typed