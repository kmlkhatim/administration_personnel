let
    Source  = Excel.Workbook(File.Contents(DossierSources & "absences.xlsx"), true, true),
    Data    = Source{[Item="Sheet1",Kind="Sheet"]}[Data],
    Types   = Table.TransformColumnTypes(Data,{{"heures_theoriques", type number},{"heures_absence", type number},{"mois", type text}}),
    // Taux d'absentéisme = Heures d'absence / Heures théoriques x 100
    Taux    = Table.AddColumn(Types,"taux_absenteisme", each [heures_absence]/[heures_theoriques]*100, type number)
in
    Taux
