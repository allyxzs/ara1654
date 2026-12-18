"""Core logic for ARA 1654 (stdlib only, offline)."""

import math
def compute(d):
    sugar=float(d.get("sugar_g_l",180)); temp=float(d.get("temp_c",25)); ph=float(d.get("ph",4.5)); hours=float(d.get("hours",72))
    if sugar<0 or hours<0 or not (0<=ph<=14): raise ValueError("invalid input")
    # Gaussian suitability around yeast-friendly 25C / pH 4.5
    suit=math.exp(-((temp-25)**2)/(2*7**2))*math.exp(-((ph-4.5)**2)/(2*1.2**2))
    completion=1-math.exp(-hours/36)  # approach to completion
    eff=0.511*suit*completion  # g ethanol per g sugar (theoretical 0.511)
    ethanol_g_l=sugar*eff; abv=ethanol_g_l/7.89  # 1% ABV ~ 7.89 g/L ethanol
    co2_g_l=ethanol_g_l*44/46
    return {"sugar_g_l":sugar,"temp_c":temp,"ph":ph,"hours":hours,
      "suitability":round(suit,4),"completion":round(completion,4),
      "ethanol_g_l":round(ethanol_g_l,2),"estimated_abv_percent":round(abv,2),
      "co2_g_l":round(co2_g_l,2),"residual_sugar_g_l":round(sugar*(1-suit*completion),2),
      "verdict":"healthy" if suit>0.7 else "stressed" if suit>0.35 else "poor conditions"}

DEMO={'sugar_g_l': 180, 'temp_c': 25, 'ph': 4.5, 'hours': 72}
SERIES=[('12h', 2.1), ('24h', 4.8), ('36h', 7.2), ('48h', 9.0), ('72h', 10.4), ('96h', 11.0)]
