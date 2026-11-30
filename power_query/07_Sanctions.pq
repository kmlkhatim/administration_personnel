let
    Source = Excel.Workbook(File.Contents(DossierSources & "sanctions.xlsx"), true, true),
    Data   = Source{[Item="Sheet1",Kind="Sheet"]}[Data],
    Types  = Table.TransformColumnTypes(Data,{{"date_sanction", type date},{"delai_procedure_jours", Int64.Type},{"contestee", type logical}}),
    Mois   = Table.AddColumn(Types,"mois", each Date.ToText([date_sanction],"yyyy-MM"), type text),
    Famille = Table.AddColumn(Mois,"famille", each if Text.StartsWith([type_sanction],"Licenciement") then "Licenciement" else "Sanction non rompant le contrat", type text)
in
    Famille
