let
    Source   = Excel.Workbook(File.Contents(DossierSources & "effectifs.xlsx"), true, true),
    Feuille  = Source{[Item="Sheet1",Kind="Sheet"]}[Data],
    Types    = Table.TransformColumnTypes(Feuille,{
                 {"date_naissance", type date},{"date_embauche", type date},{"date_sortie", type date},
                 {"salaire_brut_mensuel", Currency.Type},{"travailleur_handicape", type logical}}),
    Aujourdhui = Date.From(DateTime.LocalNow()),
    Actif    = Table.AddColumn(Types,"actif", each [date_sortie] = null or [date_sortie] > Aujourdhui, type logical),
    Age      = Table.AddColumn(Actif,"age", each Duration.Days(Aujourdhui-[date_naissance])/365.25 as number),
    Tranche  = Table.AddColumn(Age,"tranche_age", each
                 if [age] < 25 then "<25" else if [age] < 35 then "25-34" else if [age] < 45 then "35-44"
                 else if [age] < 55 then "45-54" else "55+", type text),
    Anciennete = Table.AddColumn(Tranche,"anciennete_ans", each
                 Duration.Days((if [date_sortie]=null then Aujourdhui else [date_sortie]) - [date_embauche])/365.25, type number)
in
    Anciennete
