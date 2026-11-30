// Trois requêtes à créer séparément (séparées par des lignes "// ===")
// === Processus
let
    Source = Excel.Workbook(File.Contents(DossierSources & "processus.xlsx"), true, true),
    Data   = Source{[Item="Sheet1",Kind="Sheet"]}[Data],
    Types  = Table.TransformColumnTypes(Data,{{"date", type date},{"delai_jours", Int64.Type},{"conforme_delai", type logical}})
in
    Types
// === Conformite
let
    Source = Excel.Workbook(File.Contents(DossierSources & "conformite.xlsx"), true, true),
    Data   = Source{[Item="Sheet1",Kind="Sheet"]}[Data],
    Types  = Table.TransformColumnTypes(Data,{{"total", Int64.Type},{"realisees_a_temps", Int64.Type}}),
    Taux   = Table.AddColumn(Types,"taux_respect_pct", each [realisees_a_temps]/[total]*100, type number)
in
    Taux
// === Support
let
    Source = Excel.Workbook(File.Contents(DossierSources & "support_demandes.xlsx"), true, true),
    Data   = Source{[Item="Sheet1",Kind="Sheet"]}[Data],
    Types  = Table.TransformColumnTypes(Data,{{"date", type date},{"delai_traitement_jours", type number},{"satisfaction", Int64.Type}})
in
    Types
