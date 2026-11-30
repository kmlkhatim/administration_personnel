let
    Mois    = {"2026-01","2026-02","2026-03","2026-04","2026-05","2026-06","2026-07","2026-08","2026-09","2026-10"},
    Table0  = Table.FromList(Mois, Splitter.SplitByNothing(), {"mois"}),
    Calc    = Table.AddColumn(Table0,"departs", each
                Table.RowCount(Table.SelectRows(Effectifs, (r) => r[date_sortie] <> null and Date.ToText(r[date_sortie],"yyyy-MM") = [mois])), Int64.Type),
    Moyen   = Table.AddColumn(Calc,"effectif_moyen", each
                Table.RowCount(Table.SelectRows(Absences, (a) => a[mois] = [mois])), Int64.Type),
    // Turnover = départs / effectif moyen x 100
    KPI     = Table.AddColumn(Moyen,"turnover_pct", each if [effectif_moyen]=0 then 0 else Number.Round([departs]/[effectif_moyen]*100,2), type number)
in
    KPI
