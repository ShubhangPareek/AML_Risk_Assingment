import pandas as pd
import re

# Load your results file
df = pd.read_csv("AML_Risk_Evaluation_Test_Results.csv")

# Function to normalize names
def normalize_name(name):
    name = name.lower()
    name = name.replace("&", "and")
    name = re.sub(r'[^\w\s]', '', name)  # remove punctuation
    name = re.sub(r'\b(inc|llc|ltd|pvt|private|limited|corp|corporation|company|co|dmcc|holdings|bank)\b', '', name)
    name = re.sub(r'\s+', ' ', name).strip()
    return name

# Matching logic (Prompt V2 rules)
ai_outputs = []
ai_reasons = []

for _, row in df.iterrows():
    t_name = normalize_name(row["Transaction Data"])
    db_name = normalize_name(row["High Risk Database Entry"])
    t_type = row["High Risk Database Entry Type"].strip().lower()

    # Record type check
    if t_type not in ["entity", "person"]:
        ai_outputs.append("False Match")
        ai_reasons.append("Invalid record type.")
        continue

    # Type mismatch → False
    if (t_type == "entity" and "person" in row["High Risk Database Entry Type"].lower()) or \
       (t_type == "person" and "entity" in row["High Risk Database Entry Type"].lower()):
        ai_outputs.append("False Match")
        ai_reasons.append("Record type mismatch.")
        continue

    # Entity matching rules
    if t_type == "entity":
        if t_name == db_name:
            ai_outputs.append("True Match")
            ai_reasons.append("Names match exactly after normalization.")
        elif db_name in t_name or t_name in db_name:
            if abs(len(t_name) - len(db_name)) < 5:  # similar length → possible same
                ai_outputs.append("True Match")
                ai_reasons.append("Names are very similar after normalization.")
            else:
                ai_outputs.append("False Match")
                ai_reasons.append("Names are similar but not identical; possible different entities.")
        else:
            ai_outputs.append("False Match")
            ai_reasons.append("Entity names differ significantly.")

    # Person matching rules
    elif t_type == "person":
        t_parts = sorted(t_name.split())
        db_parts = sorted(db_name.split())
        if t_parts == db_parts:
            ai_outputs.append("True Match")
            ai_reasons.append("Person names match after normalization and ignoring order.")
        else:
            ai_outputs.append("False Match")
            ai_reasons.append("Person names differ significantly.")

# Save new results
df["AI Output V2"] = ai_outputs
df["AI Reason V2"] = ai_reasons
df.to_csv("AML_Risk_Evaluation_Test_Results_V2.csv", index=False)

print("✅ Results saved to AML_Risk_Evaluation_Test_Results_V2.csv")