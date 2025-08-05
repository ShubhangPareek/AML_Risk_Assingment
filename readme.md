# AML Risk Assignment

## 📌 Overview
This repository contains the deliverables for the **AML Risk Evaluation Agent** prompt engineering assignment.  
The goal is to develop, test, and refine an AI prompt that classifies transactions as **True Match** or **False Match** against a high-risk database, while minimizing false positives and false negatives.

---

## 📂 Folder Structure

AML_Risk_Assignment/
│
├── Prompt_V1.txt                # Initial prompt version
├── Prompt_V2.txt                # Improved prompt after first refinement
├── Prompt_V3.txt                # Final refined prompt
│
├── Test_Results_V1.csv          # Results using Prompt V1
├── Test_Results_V2.csv          # Results using Prompt V2
├── Test_Results_V3.csv          # Results using Prompt V3 (final)
│
├── Data_Enhancements.docx       # Proposed data points to improve matching
└── Prompt_Refinement_Document.docx # Document detailing prompt evolution and comparison table

---

## 📜 Assignment Breakdown

### **Assignment #1 – Prompt Development & Testing**
- Developed an AI prompt capable of:
  - Validating record types (Entity vs Person).
  - Applying name normalization (case, punctuation, suffix removal).
  - Implementing matching logic for different scenarios.
  - Producing structured JSON output.
- Tested on **25 real-world-like cases** and recorded results with reasoning.

### **Assignment #2 – Prompt Version Refinement**
- **V1:** Basic normalization and type checking.
- **V2:** Added "&" to "and" replacement, stricter entity matching.
- **V3:** Added transliteration mapping and order-insensitive person matching.
- Documented changes, reasons, and performance in `Prompt_Refinement_Document.docx`.

### **Assignment #3 – Data Enhancements**
- Proposed **8 additional data points** to improve matching accuracy:
  - Legal Entity Identifier (LEI)
  - Date of Birth (for persons)
  - Country of registration/nationality
  - Parent–subsidiary relationship data
  - Alternate name/alias records
  - Industry/sector classification
  - Transaction context metadata
  - Historical match records

---

## 🚀 How to Use
1. **View Prompts**  
   Open `Prompt_V1.txt`, `Prompt_V2.txt`, or `Prompt_V3.txt` to see the logic for each version.

2. **View Results**  
   Open the corresponding `Test_Results_Vx.csv` file to see match classifications and reasoning.

3. **Understand Refinements**  
   Read `Prompt_Refinement_Document.docx` to see the refinement journey and performance comparison.

4. **Explore Data Improvements**  
   Check `Data_Enhancements.docx` for proposed additional fields to improve match accuracy.

---

## 🛠 Tech & Tools
- Prompt Engineering
- CSV data handling
- Documenting AI model refinements
- Git/GitHub for version control

---

## 📬 Author
**Shubhang Pareek**  
GitHub: [@ShubhangPareek](https://github.com/ShubhangPareek)


