"""Lit les Excel sources, calcule les KPI RH et génère sortie/dashboard.html (Chart.js, animations)."""
import json, pathlib
import pandas as pd
ROOT = pathlib.Path(__file__).resolve().parent.parent
S = ROOT/"sources_excel"
eff=pd.read_excel(S/"effectifs.xlsx"); abs_=pd.read_excel(S/"absences.xlsx"); paie=pd.read_excel(S/"paie.xlsx")
san=pd.read_excel(S/"sanctions.xlsx"); pro=pd.read_excel(S/"processus.xlsx")
sup=pd.read_excel(S/"support_demandes.xlsx"); conf=pd.read_excel(S/"conformite.xlsx")
today=pd.Timestamp("2026-11-26")
for c in ["date_naissance","date_embauche","date_sortie"]: eff[c]=pd.to_datetime(eff[c])
act=eff[eff.date_sortie.isna()|(eff.date_sortie>today)].copy()
act["age"]=(today-act.date_naissance).dt.days/365.25
bins=[0,25,35,45,55,200]; labels=["<25","25-34","35-44","45-54","55+"]
pyr=pd.cut(act.age,bins=bins,labels=labels,right=False).value_counts().reindex(labels).fillna(0)
sexe_age=pd.crosstab(pd.cut(act.age,bins=bins,labels=labels,right=False),act.sexe).reindex(labels).fillna(0)
mois=sorted(abs_.mois.unique())
am=abs_.groupby("mois").agg(a=("heures_absence","sum"),t=("heures_theoriques","sum"),n=("matricule","count")).reindex(mois)
absent=(am.a/am.t*100).round(2)
dep=eff.dropna(subset=["date_sortie"]).assign(m=lambda d:d.date_sortie.dt.strftime("%Y-%m")).groupby("m").size().reindex(mois,fill_value=0)
turn=(dep/am.n*100).round(2)
paie["err"]=(paie.bulletins_corriges/paie.bulletins_emis*100).round(2)
paie["cps"]=(paie.cout_admin_rh/paie.bulletins_emis).round(0)
conf["taux"]=conf.realisees_a_temps/conf.total*100
motif=abs_[abs_.motif!=""].groupby("motif").heures_absence.sum()
san_t=san.type_sanction.value_counts()
san_m=san.assign(m=pd.to_datetime(san.date_sanction).dt.strftime("%Y-%m")).groupby("m").size().reindex(mois,fill_value=0)
san_g=san.gravite.value_counts()
sup_c=sup.groupby("categorie").delai_traitement_jours.mean().round(2)

act["anc"]=(today-act.date_embauche).dt.days/365.25
anc=pd.cut(act.anc,[0,2,5,10,50],labels=["<2 ans","2-5 ans","5-10 ans","10+ ans"],right=False).value_counts().reindex(["<2 ans","2-5 ans","5-10 ans","10+ ans"]).fillna(0)
sal=act.groupby("departement").salaire_brut_mensuel.mean().round(0)
sexe_dep=pd.crosstab(act.departement,act.sexe)
ad=abs_.merge(eff[["matricule","departement","type_contrat"]],on="matricule")
abs_dep=(ad.groupby("departement").heures_absence.sum()/ad.groupby("departement").heures_theoriques.sum()*100).round(2)
abs_ctr=(ad.groupby("type_contrat").heures_absence.sum()/ad.groupby("type_contrat").heures_theoriques.sum()*100).round(2)
san_dep=san.merge(eff[["matricule","departement"]],on="matricule").departement.value_counts()
san_mot=san.motif.value_counts(); san_del=san.groupby("gravite").delai_procedure_jours.mean().round(1)
sat=sup.satisfaction.value_counts().sort_index(); sup_n=sup.categorie.value_counts()
conf_g=(conf.groupby("obligation").realisees_a_temps.sum()/conf.groupby("obligation").total.sum()*100).round(1)
D={
 "kpi":{
  "effectif":int(len(act)),"anciennete":round(float(((today-act.date_embauche).dt.days/365.25).mean()),1),
  "handicap":round(float(act.travailleur_handicape.mean()*100),1),"femmes":round(float((act.sexe=="F").mean()*100),1),
  "absenteisme":round(float(am.a.sum()/am.t.sum()*100),2),
  "turnover":round(float(dep.sum()/am.n.mean()*100),2),
  "hs":int(paie.heures_sup.sum()),"cout_hs":int(paie.cout_heures_sup.sum()),
  "err_paie":round(float(paie.bulletins_corriges.sum()/paie.bulletins_emis.sum()*100),2),
  "cout_admin":int(paie.cps.mean()),
  "onboarding":round(float(pro[pro.type_processus=="Onboarding"].delai_jours.mean()),1),
  "offboarding":round(float(pro[pro.type_processus=="Offboarding"].delai_jours.mean()),1),
  "conformite":round(float(conf.realisees_a_temps.sum()/conf.total.sum()*100),1),
  "delai_support":round(float(sup.delai_traitement_jours.mean()),1),"satisfaction":round(float(sup.satisfaction.mean()),2),
  "sanctions":int(len(san)),"sanctions_contestees":int(san.contestee.sum())},
 "mois":mois,
 "anc":anc.astype(int).to_dict(),"sal":sal.to_dict(),"sexe_dep_f":[int(sexe_dep.loc[d].get("F",0)) for d in sexe_dep.index],"sexe_dep_h":[int(sexe_dep.loc[d].get("H",0)) for d in sexe_dep.index],"sexe_dep_l":list(sexe_dep.index),
 "abs_dep":abs_dep.to_dict(),"abs_ctr":abs_ctr.to_dict(),"cout_hs":paie.cout_heures_sup.tolist(),"cout_admin":paie.cout_admin_rh.tolist(),
 "charges_pct":(paie.charges_patronales/paie.masse_salariale_brute*100).round(1).tolist(),"ecart":((paie.masse_salariale_brute/paie.budget_masse_salariale-1)*100).round(2).tolist(),
 "san_dep":san_dep.to_dict(),"san_mot":san_mot.to_dict(),"san_del":san_del.to_dict(),
 "sat":{str(k)+" ★":int(v) for k,v in sat.items()},"sup_n":sup_n.to_dict(),"conf_g":conf_g.to_dict(),
 "contrat":act.type_contrat.value_counts().to_dict(),
 "dept":act.departement.value_counts().to_dict(),
 "pyr_f":[int(x) for x in sexe_age.get("F",[0]*5)],"pyr_h":[int(x) for x in sexe_age.get("H",[0]*5)],
 "absent":absent.tolist(),"turn":turn.tolist(),
 "motif":{k:int(v) for k,v in motif.items()},
 "masse":paie.masse_salariale_brute.tolist(),"budget":paie.budget_masse_salariale.tolist(),"charges":paie.charges_patronales.tolist(),
 "err":paie.err.tolist(),"hs":paie.heures_sup.tolist(),
 "san_t":{k:int(v) for k,v in san_t.items()},"san_m":san_m.tolist(),"san_g":{k:int(v) for k,v in san_g.items()},
 "sup_c":sup_c.to_dict(),
 "conf":{t:conf[conf.obligation==t].taux.round(1).tolist() for t in conf.obligation.unique()},
}
html=(ROOT/"python"/"template_dashboard.html").read_text(encoding="utf-8").replace("__DATA__",json.dumps(D,ensure_ascii=False))
(ROOT/"sortie").mkdir(exist_ok=True)
(ROOT/"sortie"/"dashboard.html").write_text(html,encoding="utf-8")
(ROOT/"sortie"/"kpi.json").write_text(json.dumps(D["kpi"],ensure_ascii=False,indent=2),encoding="utf-8")
print("OK : sortie/dashboard.html généré")
