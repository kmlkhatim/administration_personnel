let
    Source = Excel.Workbook(File.Contents(DossierSources & "paie.xlsx"), true, true),
    Data   = Source{[Item="Sheet1",Kind="Sheet"]}[Data],
    Types  = Table.TransformColumnTypes(Data,{{"masse_salariale_brute", Currency.Type},{"charges_patronales", Currency.Type},{"budget_masse_salariale", Currency.Type}}),
    Ecart  = Table.AddColumn(Types,"ecart_budget_pct", each ([masse_salariale_brute]-[budget_masse_salariale])/[budget_masse_salariale]*100, type number),
    Erreur = Table.AddColumn(Ecart,"taux_erreur_paie_pct", each [bulletins_corriges]/[bulletins_emis]*100, type number),
    CoutRH = Table.AddColumn(Erreur,"cout_admin_par_salarie", each [cout_admin_rh]/[bulletins_emis], type number)
in
    CoutRH
