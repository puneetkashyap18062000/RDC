
import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Renal Dose Calculator", layout="wide")

def crcl(age, weight, scr, sex):
    c = ((140-age)*weight)/(72*scr)
    if sex == "Female":
        c *= 0.85
    return round(c,1)

def meropenem(c):
    if c >= 50: return "1 g IV q8h (or 2 g q8h high-dose)"
    elif c >= 25: return "1 g IV q12h (or 2 g q12h high-dose)"
    elif c >= 10: return "500 mg IV q12h (or 1 g q12h high-dose)"
    return "500 mg IV q24h (or 1 g q24h high-dose)"

def piptaz(c):
    if c > 40: return "Traditional: 4.5 g q6h | Extended: 4.5 g q8h over 4h"
    elif c >= 20: return "Traditional: 4.5 g q8h | Extended: 4.5 g q8h over 4h"
    return "Traditional: 4.5 g q12h | Extended: 4.5 g q12h over 4h"

def levo(c):
    if c > 50:
        return "250 mg q24h OR 500 mg q24h OR 750 mg q24h"
    elif c >= 20:
        return "250 mg q24h | 500 mg once then 250 mg q24h | 750 mg q48h"
    return "250 mg q48h | 500 mg once then 250 mg q48h | 750 mg once then 500 mg q48h"

def ceftaz_avib(c):
    if c > 50: return "2.5 g q8h"
    elif c >= 30: return "1.25 g q8h"
    else: return "0.94 g q12h"

def cotri(c):
    if c > 30: return "Full dose"
    elif c >= 15: return "Reduce dose by 50%"
    return "Reduce dose to 25–50%"

def aztreonam(c):
    if c >= 30: return "1 g q8h OR 2 g q6–8h"
    elif c >= 10: return "1 g q12h OR 2 g q12h"
    return "1 g q24h OR 2 g q24h"

def colistin(c):
    if c > 90: md="360 mg CBA/day"
    elif c >= 80: md="340 mg CBA/day"
    elif c >= 70: md="300 mg CBA/day"
    elif c >= 60: md="275 mg CBA/day"
    elif c >= 50: md="245 mg CBA/day"
    elif c >= 40: md="220 mg CBA/day"
    elif c >= 30: md="195 mg CBA/day"
    elif c >= 20: md="175 mg CBA/day"
    elif c >= 10: md="160 mg CBA/day"
    elif c >= 5: md="145 mg CBA/day"
    else: md="130 mg CBA/day"
    return f"Loading: 300 mg CBA once | Maintenance: {md}"

st.title("💊 Adult Renal Dose Calculator")

c1,c2=st.columns(2)
with c1:
    age=st.number_input("Age (years)",18,120,60)
    sex=st.selectbox("Sex",["Male","Female"])
with c2:
    weight=st.number_input("Actual Body Weight (kg)",20.0,300.0,70.0)
    scr=st.number_input("Serum Creatinine (mg/dL)",0.1,20.0,1.0)

drug=st.selectbox("Drug",[
"Meropenem","Piperacillin-Tazobactam","Levofloxacin",
"Vancomycin Intermittent","Vancomycin Continuous",
"Colistin","Ceftazidime-Avibactam","Cotrimoxazole","Aztreonam"
])

if st.button("Calculate"):
    c=crcl(age,weight,scr,sex)
    st.success(f"Creatinine Clearance (Cockcroft-Gault): {c} mL/min")

    if c>=90: stage="Normal"
    elif c>=60: stage="Mild"
    elif c>=30: stage="Moderate"
    elif c>=15: stage="Severe"
    else: stage="Kidney Failure"
    st.write("Renal Function:",stage)

    if drug=="Meropenem":
        dose=meropenem(c)
    elif drug=="Piperacillin-Tazobactam":
        dose=piptaz(c)
    elif drug=="Levofloxacin":
        dose=levo(c)
    elif drug=="Colistin":
        dose=colistin(c)
    elif drug=="Ceftazidime-Avibactam":
        dose=ceftaz_avib(c)
    elif drug=="Cotrimoxazole":
        dose=cotri(c)
    elif drug=="Aztreonam":
        dose=aztreonam(c)
    elif drug=="Vancomycin Intermittent":
        if c>=90:
            interval="q8–12h"
            ld=f"{round(weight*25)}–{round(weight*30)} mg"
            md=f"{round(weight*15)}–{round(weight*20)} mg"
        elif c>=50:
            interval="q12h"
            ld=f"{round(weight*20)}–{round(weight*25)} mg"
            md=f"{round(weight*15)}–{round(weight*20)} mg"
        elif c>=15:
            interval="q24h"
            ld=f"{round(weight*20)}–{round(weight*25)} mg"
            md=f"{round(weight*10)}–{round(weight*15)} mg"
        else:
            interval="q48–72h"
            ld=f"{round(weight*20)}–{round(weight*25)} mg"
            md=f"{round(weight*10)}–{round(weight*15)} mg"
        dose=f"Loading dose {ld}; Maintenance dose {md}; Interval {interval}"
    else:
        if c>=80: md=30
        elif c>=50: md=25
        elif c>=25: md=14
        else: md=7
        dose=f"{round(weight*md)} mg over 24h continuous infusion"

    st.subheader("Recommended Dose")
    st.info(dose)

    st.subheader("Stewardship Checklist")
    st.checkbox("CrCl documented")
    st.checkbox("Renal dose adjusted")
    st.checkbox("Culture reviewed")
    st.checkbox("Drug interactions reviewed")
    st.checkbox("TDM required")

    st.caption("For adult patients only. Verify with institutional guidelines and clinical status (AKI/dialysis may require different dosing).")
