# 🐾 Ricos Dogs Antibiotic Calculator

**A free, 24/7 veterinary antibiotic dose calculator for dogs.**

Built for veterinarians, veterinary students, and pet owners as a quick reference tool. Contains **41 single antibiotics** and **14 combination therapies** with dose ranges, frequencies, routes, special population adjustments, and commercial brand names.

> ⚠️ **Medical Disclaimer:** This tool provides estimated doses for informational purposes only. It is not a substitute for professional veterinary diagnosis or prescription. Always consult a licensed veterinarian before administering any medication.

---

## 📱 Live Demo

🔗 **[Open the Calculator](https://ricos-abx-calculator.streamlit.app)**

Works on desktop, tablet, and mobile. No installation needed.

---

## ✨ Features

- 💊 **41 Antibiotics** — Complete with dose ranges (mg/kg), frequency, administration route, clinical notes, special population adjustments, and commercial names
- 🔗 **14 Antibiotic Combinations** — Evidence-based combination therapies with strategies, indications, dosing, and safety notes
- ⚖️ **Weight-Based Calculator** — Enter patient weight (kg or lb) and get instant dose calculations
- ⚙️ **Special Populations** — Renal impairment, hepatic disease, pregnancy, and pediatric adjustments included
- 🔍 **Search & Filter** — Quick selection from dropdown menus
- 📋 **Full Reference Table** — View all 41 antibiotics in a searchable table
- 🌐 **Works 24/7** — Deployed on Streamlit Cloud, always online
- 📱 **Mobile-Friendly** — Responsive design works on any device

---

## 🖥️ Screenshots

| Calculator | Combinations | Reference Table |
|:---:|:---:|:---:|
| ![Calculator](screenshots/calculator.png) | ![Combinations](screenshots/combinations.png) | ![Table](screenshots/table.png) |

---

## 📊 Data Included

### Single Antibiotics (41)
| Category | Examples |
|----------|----------|
| Aminoglycosides | Gentamicin, Amikacin |
| Cephalosporins | Cephalexin, Cefovecin, Cefazolin, Ceftiofur |
| Fluoroquinolones | Enrofloxacin, Pradofloxacin, Ciprofloxacin |
| Penicillins | Amoxicillin, Amoxicillin-Clavulanate, Ampicillin |
| Tetracyclines | Doxycycline, Minocycline, Tetracycline |
| Macrolides | Azithromycin, Erythromycin, Clarithromycin |
| Lincosamides | Clindamycin, Lincomycin |
| Miscellaneous | Metronidazole, Chloramphenicol, Rifampin |
| Reserve Antibiotics | Tigecycline, Daptomycin, Ceftaroline, Telavancin |
| Topical | Mupirocin, Fusidic Acid |

### Combination Therapies (14)
Including Amoxicillin-Clavulanate, Cephalexin-Gentamicin, Enrofloxacin-Metronidazole, Imipenem-Cilastatin, and more.

---

## 🚀 How to Run Locally

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/ricos-dogs-antibiotic-calculator.git

# Navigate to the folder
cd ricos-dogs-antibiotic-calculator

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py