let
    Source = Absences,
    Groupe = Table.Group(Source,{"mois"},{
        {"heures_absence", each List.Sum([heures_absence]), type number},
        {"heures_theoriques", each List.Sum([heures_theoriques]), type number}}),
    KPI    = Table.AddColumn(Groupe,"taux_absenteisme_pct", each Number.Round([heures_absence]/[heures_theoriques]*100,2), type number)
in
    KPI
