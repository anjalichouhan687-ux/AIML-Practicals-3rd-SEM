# Practical 18: Expert System for Car Fault Diagnosis (IF-THEN rules)

rules = [
    ({"engine_not_start", "lights_dim"},      "Battery is weak or dead"),
    ({"engine_not_start", "fuel_gauge_empty"}, "Fuel tank is empty"),
    ({"overheating", "coolant_low"},          "Coolant leak"),
    ({"brake_noise"},                         "Brake pads are worn out"),
    ({"car_pulls_one_side"},                  "Wheel alignment or tyre pressure problem"),
]

questions = {
    "engine_not_start": "Does the engine fail to start?",
    "lights_dim": "Are the headlights dim?",
    "fuel_gauge_empty": "Is the fuel gauge showing empty?",
    "overheating": "Is the engine overheating?",
    "coolant_low": "Is the coolant level low?",
    "brake_noise": "Is there noise while braking?",
    "car_pulls_one_side": "Does the car pull to one side?",
}

symptoms = set()
for key, question in questions.items():
    if input(question + " (y/n): ").strip().lower() == "y":
        symptoms.add(key)

found = [fault for conditions, fault in rules if conditions <= symptoms]

print("\nDiagnosis:")
if found:
    for fault in found:
        print("-", fault)
else:
    print("No matching fault. Please visit a mechanic.")
