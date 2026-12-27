rules = [
    {"if": {"fever", "cough"}, "then": "flu"},
    {"if": {"fever", "rash"}, "then": "measles"},
    {"if": {"headache", "nausea"}, "then": "migraine"},
    {"if": {"sneezing", "runny nose"}, "then": "cold"},
    {"if": {"fever", "cough", "difficult breathing"},
     "then": "COVID-19"},
    {"if": {"sore throat", "fever"}, "then": "strep throat"},
    {"if": {"fatigue", "muscles pain"}, "then": "influenza"},
    {"if": {"itchy eyes", "snoozing"}, "then": "Allergy"}
]
def diagnose(symptoms):
    matched_disease = []
    explanations = []

    for rule in rules:
        if rule["if"].issubset(symptoms):

            matched_disease.append(rule["then"])

            explanations.append(
                f"IF {', '.join(rule['if'])}"
                f" THEN {rule['then']}"
            )

    return matched_disease, explanations
def get_user_symptoms():

    print("Enter symptoms one by one")
    print("Type 'done' when finished.")

    symptoms = set()

    while True:
        symptom = input("Symptom: ").strip().lower()

        if symptom == "done":
            break

        if symptom:
            symptoms.add(symptom)

    return symptoms
def main():

    print("In Medical Expert System")
    user_symptoms = get_user_symptoms()

    if not user_symptoms:
        print("No symptoms entered.")
        return

    diagnoses, explanations = diagnose(user_symptoms)

    print("\nIn possible Result:")

    if diagnoses:
        for disease in diagnoses:
            print("-", disease)

        print("\nIn Explanation")

        for explanation in explanations:
            print("-", explanation)

    else:
        print("No matching rule found.")

if __name__ == "__main__":
    main()