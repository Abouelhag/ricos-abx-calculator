import streamlit as st
from PIL import Image
import os

st.set_page_config(
    page_title="Ricos Dogs Antibiotic Calculator",
    page_icon="💊",
    layout="wide"
)

# ============================================
# SIDEBAR - LOGOS, DEVELOPER, SPONSOR, PAYMENT
# ============================================
with st.sidebar:
    # --- LOGOS ---
    col1, col2 = st.columns(2)
    with col1:
        if os.path.exists("app_logo.png"):
            st.image("app_logo.png", width=120)
        else:
            st.markdown("### 🐾 RICOS")
            st.markdown("#### VETERINARY CLINIC")
    with col2:
        if os.path.exists("ricos_logo.png"):
            st.image("ricos_logo.png", width=120)
        else:
            st.markdown("### 📚 RICOS")
            st.markdown("#### PUBLISHER LLC")

    st.markdown("---")

    # --- DEVELOPER INFO ---
    st.markdown("### 👨‍🔬 Developed by")
    st.markdown("**Prof. Dr. Abouelhag H. A.**")
    st.markdown("*Professor of Microbiology*")
    st.markdown("*and Immunology*")
    st.markdown("*Veterinary Research Institute*")
    st.markdown("*National Research Centre*")
    st.markdown("*Dokki, Egypt*")

    st.markdown("---")

    # --- SPONSOR INFO ---
    st.markdown("### 💼 Sponsored by")
    st.markdown("**Ricos Publisher LLC**")

    st.markdown("---")

    # ============================================
    # PAYMENT SECTION
    # ============================================
    st.markdown("### 🔓 Get Full Access")
    st.markdown("*Unlock all features*")

    # --- PAYPAL ---
    st.markdown("#### 💳 Pay with PayPal")
    st.markdown("**Account:** `drabouelhag5@gmail.com`")
    st.markdown("""
    <form action="https://www.paypal.com/cgi-bin/webscr" method="post" target="_blank">
    <input type="hidden" name="cmd" value="_xclick">
    <input type="hidden" name="business" value="drabouelhag5@gmail.com">
    <input type="hidden" name="item_name" value="Ricos Dogs Antibiotic Calculator - Full Access">
    <input type="hidden" name="amount" value="4.99">
    <input type="hidden" name="currency_code" value="USD">
    <input type="image" src="https://www.paypalobjects.com/en_US/i/btn/btn_buynow_LG.gif" border="0" name="submit" alt="Pay with PayPal">
    </form>
    """, unsafe_allow_html=True)

    st.markdown("[Or pay via PayPal.Me](https://www.paypal.com/paypalme/drabouelhag5/4.99)")

    st.markdown("---")

    # --- VODAFONE CASH ---
    st.markdown("#### 📱 Vodafone Cash (Egypt)")
    st.markdown("**Number:** `01002811810`")
    st.markdown("*Send payment via Vodafone Cash*")
    st.markdown("*and email receipt to:*")
    st.markdown("`drabouelhag5@gmail.com`")

    st.markdown("---")

    # --- APP STORE LINKS ---
    st.markdown("### 📱 Download Our App")
    st.markdown("[Google Play](https://play.google.com)")
    st.markdown("[App Store](https://apple.com)")

    st.markdown("---")
    st.caption("© 2025 Ricos Publisher LLC")
    st.caption("All rights reserved.")
    st.caption("Version 1.0.0")

# ============================================
# SINGLE ANTIBIOTIC DATABASE (41 antibiotics)
# ============================================
antibiotics = [
    ["Gentamicin","10-14 mg/kg","Every 24 hours","IM/IV/SC","Nephrotoxic; monitor renal function before and during treatment","Renal disease: avoid or extend to 48-72h; Puppies: reduce frequency; Pregnancy: only if necessary","Gentaved, Gentocin, GenOne, Otomax, Mometavet"],
    ["Amikacin","15-30 mg/kg","Every 24 hours","IM/IV/SC","Similar to gentamicin; commonly used for osteomyelitis","Renal disease: avoid or extend to 48-72h; Puppies: reduce frequency; Avoid dehydration","Amiglyde-V, Amikin, AmiJect D"],
    ["Dihydrostreptomycin","11 mg/kg","Every 12 hours","Deep IM","Used primarily for Leptospira infections","Renal impairment: avoid; Puppies: reduced clearance","Shotapen LA, Penstrep 20/20, Sterplak 1, Sustrepen"],
    ["Cephalexin","20-30 mg/kg","Every 12 hours","Oral","First-generation cephalosporin; skin infections, UTI","Safe in puppies over 8 weeks; Safe in seniors; Safe in pregnancy","Rilexine, Keflex, Vetolexin"],
    ["Cefadroxil","20 mg/kg","Every 12 hours","Oral","First-generation cephalosporin; similar to cephalexin","Safe in puppies over 8 weeks; Safe in seniors; Safe in pregnancy","Cefa-Tabs, Duricef, Cefa-Drops, Semelcef"],
    ["Cefpodoxime","5-10 mg/kg","Every 24 hours","Oral","Third-generation cephalosporin; once-daily dosing","Safe in puppies over 8 weeks","Simplicef, Cefpoderm, Vantin"],
    ["Cefovecin","8 mg/kg","Every 14 days","SC","Long-acting injectable (Convenia); 14-day coverage","Not recommended under 12 weeks","Convenia, Solovecin"],
    ["Ceftiofur","2.2 mg/kg","Every 24-48 hours","SC/IM","Broad-spectrum injectable cephalosporin","Avoid in monogastric neonates unless life-saving","Naxcel, Ceftiflex, Ceptifi 4P"],
    ["Cefazolin","30 mg/kg","Every 8 hours","IV/IM","First-generation injectable; surgical prophylaxis","Safe in renal impairment; No adjustment needed","Ancef, Kefzol, Zolicef"],
    ["Oxacillin","22 mg/kg","Every 8 hours","Oral/IV","Penicillinase-resistant penicillin; MSSA infections","Metabolized hepatically; safe in renal disease","Human brands only"],
    ["Enrofloxacin","5-20 mg/kg","Every 24 hours","Oral/IV/SC","Fluoroquinolone; cartilage toxicity risk in young dogs","Avoid under 12-18 months (large breeds); Avoid pregnancy","Baytril, Enroflox"],
    ["Pradofloxacin","3-5 mg/kg","Every 24 hours","Oral","Third-generation fluoroquinolone; improved safety","Do not use under 12 months","Veraflox"],
    ["Orbifloxacin","2.5-7.5 mg/kg","Every 24 hours","Oral","Fluoroquinolone for UTI and skin infections","Avoid in growing dogs under 12 months","Orbax"],
    ["Ciprofloxacin","25-50 mg/kg","Every 24 hours","Oral","Human fluoroquinolone; not optimal for dogs","Avoid in puppies","Cipro, Ciloxan"],
    ["Amoxicillin","10-20 mg/kg","Every 8-12 hours","Oral","Broad-spectrum aminopenicillin","Very safe in all ages; Safe in pregnancy","Amoxi-Tabs, Biomox, Bimox"],
    ["Amoxicillin-Clavulanate","12.5-13.75 mg/kg","Every 12 hours","Oral","Overcomes beta-lactamase resistance","Safe in puppies and seniors; Safe in pregnancy","Clavamox, Clavacillin, Augmentin, Synulox"],
    ["Ampicillin","6-6.5 mg/kg","Every 8-12 hours","SC/IM/IV","Injectable aminopenicillin","Reduce frequency in renal failure","Polyflex, Polycillin-N, Totacillin-N, Omni-Pen"],
    ["Penicillin G (Potassium)","20000-40000 IU/kg","Every 8-12 hours","IM/IV","Natural penicillin; Gram-positive coverage","Safe in pregnancy","Crystacillin, Flo-Cillin, Pfizerpen"],
    ["Trimethoprim-Sulfadiazine","15-30 mg/kg","Every 12 hours","Oral","Monitor for KCS with long-term use","Avoid under 6 weeks; Avoid near term in pregnancy","Tribrissen, Di-Biotic, Uniprim, Borgal"],
    ["Sulfamethoxazole with TMP","25-50 mg/kg","Every 12-24 hours","Oral","Ensure hydration during treatment","Not for young puppies","Bactrim, Sulfatrim, Co-trimoxazole, Primazol"],
    ["Tetracycline","4.4-11 IV or 22 PO mg/kg","IV/IM q8-12h or PO q8h","Oral/IM/IV","Bacteriostatic; binds divalent cations","Avoid under 6 months; Avoid pregnancy/lactation","Panmycin, Achromycin, Tetracyn"],
    ["Oxytetracycline","10 IV or 20 PO mg/kg","IV q12h or PO q8h","IV/IM/PO/SC","Short-acting tetracycline","Avoid in young animals and pregnancy","Terramycin, Liquamycin, Oxtra DD"],
    ["Doxycycline","5-10 mg/kg","Every 24 hours","Oral","Long-acting; excellent tissue penetration","Safer in young animals; Safe in hepatic disease","Vibramycin, Doxy 100, Doxirobe, Monodox, Oracea, Doryx"],
    ["Minocycline","5-10 mg/kg","Every 12 hours","Oral","High lipid solubility; CNS penetration","Safer than tetracycline for tooth staining","Minocin, Solodyn, Arestin, Dynacin"],
    ["Azithromycin","10 mg/kg","Every 24 hours","Oral","Macrolide; anti-inflammatory effects","Safe in puppies and pregnancy","Generic or human brands"],
    ["Erythromycin","15-30 mg/kg","Every 8 hours","Oral","Macrolide; GI side effects common","Safe in puppies but may cause vomiting","Erythrocin"],
    ["Clarithromycin","7.5-15 mg/kg","Every 12 hours","Oral","Macrolide; better GI tolerability","Caution in hepatic disease","Biaxin"],
    ["Tulathromycin","2.5-5 mg/kg","Single dose","SC","Long-acting macrolide","Not typically used in dogs; off-label","Draxxin, Tulinovet, Tulaven"],
    ["Clindamycin","11-22 mg/kg","Every 12 hours","Oral/IM","Excellent bone and dental penetration","Safe in puppies over 8 weeks","Antirobe, Clinacin, Clindabactin, Zodon"],
    ["Lincomycin","10-20 mg/kg","Every 12 hours","Oral/IM","Similar to clindamycin but less potent","Avoid in rabbits and rodents","Lincocin, Lincomix"],
    ["Chloramphenicol","40-50 mg/kg","Every 8 hours","Oral","Risk of aplastic anemia in humans; wear gloves!","Reduce dose in puppies; Avoid hepatic disease","Chloromycetin, Viceton"],
    ["Metronidazole","10-15 mg/kg","Every 12-24 hours","Oral","Anaerobic bacteria and protozoa; also for IBD","Safe in puppies at low doses; Reduce 50% in hepatic failure","Flagyl, Ayradia, Metizol, Protostat"],
    ["Rifampin","5-10 mg/kg","Every 12-24 hours","Oral","Reserved for MDR infections","Contraindicated in hepatic disease","Rifadin, Rifampicin"],
    ["Fosfomycin (Tromethamine)","40-80 mg/kg","Every 12-24 hours","Oral","Bactericidal; alternative for MDR","Never use in cats (nephrotoxic)","Monurol (human), Fosbac Plus T"],
    ["Tigecycline","1-2 loading then 0.5-1 mg/kg","Every 12-24 hours","IV","Glycylcycline; last-resort","Reserved for hospitalized cases; Monitor LFTs","Tygacil"],
    ["Daptomycin","10-12 mg/kg","Once daily","IV","Lipopeptide; Gram-positive coverage","Neonatal: more sensitive","Cubicin"],
    ["Virginiamycin","15-20 mg/kg","Every 8-12 hours","Oral/IV","Streptogramin combination; resistant Gram-positives","Limited data; Reserved for resistant infections","Virginiamycin (feed grade)"],
    ["Ceftaroline","10-15 mg/kg","Every 12 hours","IV","5th-gen cephalosporin; active against MRSA","Extrapolated from human data; Use with caution","Zinforo (EU), Teflaro (US)"],
    ["Telavancin","10 mg/kg","Once daily","IV","Lipoglycopeptide; dual mechanism","Reserved for severe resistant infections","Vibativ"],
    ["Mupirocin (topical)","Topical only","Twice daily","Topical","For superficial pyoderma","Avoid ingestion; External use only","Bactroban, Muricin, Centany"],
    ["Fusidic Acid (topical)","Topical only","Twice daily","Topical","Often combined with betamethasone","Dermatological use only","Fucithalmic, Isathal, Trigoderm, Isaderm"],
]

# ============================================
# COMBINATION THERAPIES DATABASE (14 combos)
# ============================================
combinations = [
    ["Amoxicillin + Clavulanate (Clavamox, Augmentin)","Augmentation","Skin, respiratory, UTI, bite wounds","13.75 mg/kg PO every 12 hours","Renal: extend to q24h if CrCl <30; Hepatic: no change; Puppies/Seniors: safe; Pregnancy: safe","Widely used; well-tolerated"],
    ["Cephalexin + Gentamicin","Synergistic broad-spectrum","Mixed infections, sepsis, osteomyelitis","Cephalexin: 20-30; Gentamicin: 10-14 mg/kg","Renal: avoid gentamicin or extend to q48-72h; Puppies: reduce gentamicin; Pregnancy: avoid gentamicin","Monitor renal function"],
    ["Ampicillin + Enrofloxacin + Metronidazole","Empiric broad coverage","Septic neutropenia, pyometra","Dosed individually per monotherapy","Renal: reduce enrofloxacin to q48h; Hepatic: reduce metronidazole 50%; Puppies: avoid enrofloxacin; Pregnancy: avoid enrofloxacin","Life-threatening infections only"],
    ["Amikacin + Neopolybac (topical)","Surface attack","Canine corneal ulcers","Topical only","No systemic adjustment","Safe in all ages when topical"],
    ["Ofloxacin + Neopolybac (topical/systemic)","Surface attack","Canine corneal ulcers","Ofloxacin: 5-10 PO q24h (if systemic)","Renal: extend ofloxacin to q48h; Puppies: avoid systemic ofloxacin <12mo; Topical: no adjustment","Topical preferred"],
    ["Enrofloxacin + Metronidazole","Mixed infection coverage","Peritonitis, abscesses","Enro: 10 q12h; Metro: 10-15 mg/kg","Renal: extend enro to q48h; Hepatic: reduce metro 50%; Puppies: avoid enro; Pregnancy: avoid enro","Monitor for neurotoxicity (metronidazole)"],
    ["Cefazolin + Enrofloxacin (+ Metronidazole)","Multi-class empiric","Septic peritonitis, post-op","Cefazolin: 30 IV/IM q8h; Enro: 10 mg/kg","Renal: adjust enro; Hepatic: reduce metro if added; Puppies: avoid enro","Commonly used in hospitalized dogs"],
    ["Imipenem + Cilastatin (Primaxin)","Augmentation (last-resort)","MDR infections","Imipenem: 5-10 IV q6-8h","Renal: extend interval based on CrCl; Puppies: caution; Pregnancy: avoid unless life-saving","Reserved for confirmed resistance"],
    ["Doxycycline + Meropenem","Synergistic (biothreat)","Severe anthrax","Doxy: 5-10 PO q24h; Mero: 8-12 IV q8h","Renal: extend meropenem; Puppies: doxy safe >8wk; Pregnancy: avoid doxy","Rare; CDC-guided use"],
    ["Chlorhexidine + Azoles (topical)","Surface attack","MDR pyoderma, Malassezia","Topical only","No systemic adjustment","Safe in all ages"],
    ["Ticarcillin + Clavulanate","Augmentation","Resistant Pseudomonas","Ticarcillin: 50-100 IV q6-8h","Renal: extend interval; Hepatic: no change; Puppies/Seniors: weight-based; Pregnancy: safe","Off-label; hospitalized use"],
    ["Ampicillin + Sulbactam (Unasyn)","Augmentation","Surgical infections, bite wounds","Ampicillin: 10-20 IV/IM q6-8h","Renal: extend to q12-24h; Hepatic: no change; Puppies/Seniors: safe; Pregnancy: safe","Injectable alternative to Clavamox"],
    ["Sulfamethoxazole + Trimethoprim","Synergistic","Respiratory, UTI, GI","24 mg/kg/day divided q12h","Renal: avoid if CrCl <30; Hepatic: caution, reduce 50%; Puppies: avoid <6wk; Pregnancy: avoid near term","Monitor for KCS (dry eye) in dogs"],
    ["Lincomycin + Spectinomycin","Synergistic","Respiratory, skin, arthritis","30 mg/kg/day (10+20)","Renal: no adjustment; Hepatic: reduce 25-50%; Puppies: safe; Pregnancy: avoid if possible","Repeat q12-24h for 3-7 days"],
]

# ============================================
# MAIN APP INTERFACE
# ============================================
st.title("🐾 Ricos Dogs Antibiotic Calculator")
st.caption("Quick reference for veterinary antibiotics – Always consult a veterinarian.")

# --- TABS ---
tab1, tab2 = st.tabs(["💊 Single Antibiotics", "🔗 Combination Therapies"])

# ============================================
# TAB 1: SINGLE ANTIBIOTIC CALCULATOR
# ============================================
with tab1:
    st.subheader("Single Antibiotic Dose Calculator")

    with st.expander("⚠️ MEDICAL DISCLAIMER - Read Before Use", expanded=False):
        st.error(
            "**This tool provides estimated doses for informational purposes only.**\n\n"
            "It is **not** a substitute for professional veterinary diagnosis or prescription. "
            "Always consult a licensed veterinarian before administering any medication."
        )

    drug_names = [a[0] for a in antibiotics]
    selected_name = st.selectbox("Select Antibiotic", drug_names)

    selected_drug = None
    for a in antibiotics:
        if a[0] == selected_name:
            selected_drug = a
            break

    col1, col2 = st.columns(2)
    with col1:
        weight = st.number_input("Weight", min_value=0.0, step=0.1, format="%.1f")
    with col2:
        unit = st.radio("Unit", ["kg", "lb"], horizontal=True)

    weight_kg = weight if unit == "kg" else weight * 0.453592

    if st.button("🔍 Calculate Dose", type="primary", use_container_width=True):
        if selected_drug is None:
            st.error("Please select an antibiotic.")
        elif weight_kg <= 0:
            st.error("Please enter a valid weight.")
        else:
            dose_str = selected_drug[1]
            dose_str_clean = dose_str.replace("mg/kg","").strip()

            if "-" in dose_str_clean:
                parts = dose_str_clean.split("-")
                min_dose = float(parts[0].strip()) * weight_kg
                max_val = parts[1].split()[0] if " " in parts[1] else parts[1]
                max_dose = float(max_val.strip()) * weight_kg
                st.success(f"### Dose: {min_dose:.1f} – {max_dose:.1f} mg")
            elif "IU" in dose_str_clean:
                st.success(f"### Dose: {dose_str_clean}")
                st.info("IU/kg dosing - calculate based on exact formulation.")
            else:
                try:
                    single_dose = float(dose_str_clean.split()[0]) * weight_kg
                    st.success(f"### Dose: {single_dose:.1f} mg")
                except:
                    st.success(f"### Dose: {dose_str}")

            st.write(f"**Frequency:** {selected_drug[2]}")
            st.write(f"**Route:** {selected_drug[3]}")
            st.info(f"📝 **Notes:** {selected_drug[4]}")

            with st.expander("⚙️ Special Population Adjustments"):
                st.warning(selected_drug[5])

            with st.expander("🏷️ Commercial Names"):
                st.write(selected_drug[6])

    with st.expander("📋 View All 41 Antibiotics Reference Table"):
        import pandas as pd
        table_data = []
        for a in antibiotics:
            table_data.append({
                "Name": a[0],
                "Dose": a[1],
                "Frequency": a[2],
                "Route": a[3],
                "Notes": a[4],
                "Brands": a[6]
            })
        st.dataframe(table_data, use_container_width=True)

# ============================================
# TAB 2: COMBINATION THERAPIES
# ============================================
with tab2:
    st.subheader("Antibiotic Combinations for Dogs")
    st.caption("⚠️ For reference only. Always consult a veterinarian.")

    for combo in combinations:
        with st.expander(f"💊 {combo[0]}", expanded=False):
            st.write(f"**Strategy:** {combo[1]}")
            st.write(f"**Clinical Indication:** {combo[2]}")
            st.write(f"**Dose:** {combo[3]}")
            st.warning(f"**Dose Adjustments:** {combo[4]}")
            st.info(f"**Key Notes:** {combo[5]}")

# ============================================
# FOOTER
# ============================================
st.markdown("---")
st.markdown("#### ⚠️ Always consult a veterinarian before treating your dog.")
st.caption("© 2025 Ricos Publisher LLC | Developed by Prof. Dr. Abouelhag H. A. | NRC, Dokki, Egypt")
