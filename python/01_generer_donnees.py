"""Génère les fichiers sources Excel d'exemple (données fictives)."""
import random, pathlib
import pandas as pd
from datetime import date, timedelta
random.seed(42)
OUT = pathlib.Path(__file__).resolve().parent.parent / "sources_excel"
DEPTS = ["Production","Logistique","Commercial","Finance","RH","IT","Qualité"]
CONTRATS = ["CDI"]*70 + ["CDD"]*18 + ["Intérim"]*7 + ["Apprentissage"]*5
MOIS = pd.period_range("2026-01","2026-10",freq="M")

# --- Effectifs
rows=[]
for i in range(1,141):
    naiss = date(1962,1,1)+timedelta(days=random.randint(0,365*40))
    emb = date(2012,1,1)+timedelta(days=random.randint(0,365*14+300))
    sortie=None
    if random.random()<0.14:
        s = date(2026,1,1)+timedelta(days=random.randint(0,300))
        sortie = s if s>emb else None
    rows.append(dict(matricule=f"E{i:04d}", nom=f"Salarié {i}", sexe=random.choice(["F","H"]),
        date_naissance=naiss, date_embauche=emb, date_sortie=sortie,
        type_contrat=random.choice(CONTRATS), departement=random.choice(DEPTS),
        travailleur_handicape=random.random()<0.05,
        salaire_brut_mensuel=round(random.gauss(3600,900)/10)*10))
eff=pd.DataFrame(rows); eff["salaire_brut_mensuel"]=eff["salaire_brut_mensuel"].clip(2000,8000)
eff.to_excel(OUT/"effectifs.xlsx",index=False)

# --- Absences (mensuel par salarié)
MOTIFS=["Maladie","Accident du travail","Congé maternité/paternité","Autre"]
rows=[]
for _,e in eff.iterrows():
    for m in MOIS:
        d0=m.start_time.date()
        if e.date_embauche>m.end_time.date() or (e.date_sortie and e.date_sortie<d0): continue
        h=0
        if random.random()<0.28: h=random.choice([7,14,21,35,70])
        rows.append(dict(matricule=e.matricule,mois=m.strftime("%Y-%m"),heures_theoriques=151.67,
            heures_absence=h,motif=random.choices(MOTIFS,[70,5,10,15])[0] if h else ""))
pd.DataFrame(rows).to_excel(OUT/"absences.xlsx",index=False)

# --- Paie
rows=[]
base=eff.salaire_brut_mensuel.sum()*0.78
for k,m in enumerate(MOIS):
    mb=round(base*(1+0.004*k)+random.randint(-9000,9000))
    hs=random.randint(120,420)
    rows.append(dict(mois=m.strftime("%Y-%m"),masse_salariale_brute=mb,charges_patronales=round(mb*0.42),
        budget_masse_salariale=round(base*(1+0.003*k)),
        bulletins_emis=random.randint(105,118),
        bulletins_corriges=random.choices([0,1,2,3,4],[25,35,25,10,5])[0],
        heures_sup=hs,cout_heures_sup=round(hs*29.5),cout_admin_rh=random.randint(21000,26000)))
pd.DataFrame(rows).to_excel(OUT/"paie.xlsx",index=False)

# --- Sanctions disciplinaires
TYPES=[("Avertissement","Mineure"),("Blâme","Mineure"),("Mise à pied disciplinaire","Moyenne"),
       ("Mutation disciplinaire","Moyenne"),("Rétrogradation","Grave"),
       ("Licenciement pour faute simple","Grave"),("Licenciement pour faute grave","Grave"),
       ("Licenciement pour faute lourde","Grave")]
MOT=["Retards répétés","Absence injustifiée","Insubordination","Non-respect sécurité","Comportement inapproprié","Manquement professionnel"]
rows=[]
for n in range(1,36):
    t=random.choices(TYPES,[30,18,16,4,3,12,6,1])[0]
    d=date(2026,1,5)+timedelta(days=random.randint(0,295))
    rows.append(dict(id_sanction=f"S{n:03d}",matricule=random.choice(list(eff.matricule)),date_sanction=d,
        type_sanction=t[0],gravite=t[1],motif=random.choice(MOT),
        delai_procedure_jours=random.randint(3,30),contestee=random.random()<0.12))
pd.DataFrame(rows).to_excel(OUT/"sanctions.xlsx",index=False)

# --- Processus administratifs
rows=[]
for n in range(1,61):
    kind=random.choice(["Onboarding","Offboarding"])
    d=date(2026,1,5)+timedelta(days=random.randint(0,295))
    rows.append(dict(id=n,type_processus=kind,date=d,delai_jours=max(1,round(random.gauss(5 if kind=="Onboarding" else 4,1.5))),
        conforme_delai=random.random()<0.88))
pd.DataFrame(rows).to_excel(OUT/"processus.xlsx",index=False)
rows=[]
for n in range(1,201):
    d=date(2026,1,5)+timedelta(days=random.randint(0,295))
    rows.append(dict(id_demande=n,date=d,categorie=random.choice(["Congés","Attestation","Note de frais","Autre"]),
        delai_traitement_jours=max(0,round(random.gauss(2.2,1.3),1)),satisfaction=random.choices([1,2,3,4,5],[3,7,20,40,30])[0]))
pd.DataFrame(rows).to_excel(OUT/"support_demandes.xlsx",index=False)
obl=[]
for typ in ["Déclarations sociales (DSN)","Visites médicales","Renouvellements de contrats"]:
    for m in MOIS:
        tot=random.randint(8,30) if typ!="Déclarations sociales (DSN)" else 1
        obl.append(dict(mois=m.strftime("%Y-%m"),obligation=typ,total=tot,realisees_a_temps=tot-random.choices([0,1,2],[70,25,5])[0]))
pd.DataFrame(obl).to_excel(OUT/"conformite.xlsx",index=False)
print("OK : fichiers Excel générés dans",OUT)
