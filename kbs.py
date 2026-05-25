# TASK 1: KNOWLEDGE BASE DESIGN (Facts, Symptoms, Diseases, & Rules)

SYMPTOMS_MAP = {
    "1": "Fever",
    "2": "Headache",
    "3": "Cough",
    "4": "Chest Pain",
    "5": "Sneezing",
    "6": "Runny Nose",
    "7": "Fatigue",
    "8": "Sore Throat",
    "9": "Vomiting",
    "10": "Diarrhea"
}

DISEASE_RULES = {
    "Malaria": ["Fever", "Headache", "Fatigue"],
    "Pneumonia": ["Cough", "Chest Pain", "Fatigue"],
    "Flu": ["Sneezing", "Runny Nose", "Sore Throat"],
    "Food Poisoning": ["Vomiting", "Diarrhea", "Fatigue"]
}

# TASK 2: RULE-BASED SYSTEM (Inference Engine)

def display_menu():
    """Displays available symptoms to the user with their corresponding numbers."""
    print("\n=========================================")
    print("      MEDICAL EXPERT DIAGNOSIS SYSTEM    ")
    print("=========================================")
    print("Please select your symptoms from the list below:")
    for number, symptom in SYMPTOMS_MAP.items():
        print(f"  [{number}] {symptom}")
    print("=========================================")

def get_user_symptoms():
    """Accepts symptom numbers as input and maps them back to text names."""
    print("\nEnter the numbers corresponding to your symptoms, separated by commas.")
    print("Example input: 1, 2, 7")
    
    user_input = input("Your Selection: ")
    
    selected_numbers = [num.strip() for num in user_input.split(",") if num.strip()]
    
    selected_symptoms = []
    invalid_inputs = []
    
    for num in selected_numbers:
        if num in SYMPTOMS_MAP:
            selected_symptoms.append(SYMPTOMS_MAP[num])
        else:
            invalid_inputs.append(num)
            
    if invalid_inputs:
        print(f"\n⚠️  Warning: Ignored invalid selection(s): {', '.join(invalid_inputs)}")
        
    return selected_symptoms

def infer_diagnosis(patient_symptoms):
    """
    Applies IF-THEN rules (Logical Inference / Forward Chaining).
    Checks if the patient's symptoms completely satisfy any disease rule.
    """
    diagnoses = []
    patient_symptoms_set = set(patient_symptoms)
    
    for disease, required_symptoms in DISEASE_RULES.items():
        required_set = set(required_symptoms)
        
        # IF all required symptoms for a disease are present in the patient's inputs
        if required_set.issubset(patient_symptoms_set):
            diagnoses.append(disease)
            
    return diagnoses

def main():
    # 1. Show menu to user
    display_menu()
    
    # 2. Accept symptoms as input
    chosen_symptoms = get_user_symptoms()
    
    if not chosen_symptoms:
        print("\n❌ Error: No valid symptoms selected. Unable to run diagnosis.")
        return
        
    print(f"\nAnalyzing symptoms: {', '.join(chosen_symptoms)}...")
    print("Applying logical inference engine rules...")
    
    # 3. Apply rules and extract matching diseases
    results = infer_diagnosis(chosen_symptoms)
    
    # 4. Display the possible illness outcome
    print("\n---------------- DIAGNOSIS RESULT ----------------")
    if results:
        print(f"  Possible Illness Detected: {', '.join(results)}")
        print("  Please consult a medical professional for official treatment.")
    else:
        print("  No match found in the knowledge base for this exact symptom combination.")
    print("--------------------------------------------------\n")

if __name__ == "__main__":
    main()