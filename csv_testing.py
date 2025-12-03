import csv
import random


def generate_hospital_data(filename="Doctor.csv"):
    # 1. SETUP DATA
    first_names = ["Vikram", "Anjali", "Suresh", "Neha", "Amit", "Pooja",
                   "Raj", "Anita", "Deepak", "Sonia", "Kunal", "Ritu", "Arjun",
                   "Meera", "Rohit", "Sneha", "Kavita", "Rahul"]
    last_names = ["Malhotra", "Saxena", "Iyer", "Nair", "Reddy", "Chopra",
                  "Bhatia", "Singhania", "Agarwal", "Khanna", "Verma", "Patel",
                  "Sharma", "Das", "Mukherjee", "Rao"]

    positions = ["Head of Department", "Senior Consultant", "Junior Resident",
                 "Senior Resident", "Attending Physician"]

    departments = [
        "General Medicine Department", "Cardiology Department", "Neurology Department",
        "Orthopedics Department", "Pediatrics Department", "Gynecology & Obstetrics Department",
        "Dermatology Department", "Ophthalmology Department", "ENT (Ear, Nose, Throat) Department",
        "Psychiatry Department", "Urology Department", "Gastroenterology Department",
        "Oncology Department", "Pulmonology Department", "Nephrology Department",
        "General Surgery Department"
    ]

    # 2. CREATE FILE (Overwrite mode)
    with open(filename, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["Name", "Position", "Department", "Available Time Slots"])
        writer.writeheader()

        for dept in departments:

            # --- INTERVAL LOGIC ---
            if dept == "General Medicine Department":
                interval = 15
                # Gen Med has smaller intervals, so we can fit MORE slots.
                # Range: 20 to 30 slots
                min_slots_to_pick = 20
                max_slots_to_pick = 30
            elif dept == "Psychiatry Department":
                interval = 40
                # Psychiatry has huge intervals, max possible is only ~12 slots in 8 hours.
                # Range: 8 to 11 slots
                min_slots_to_pick = 8
                max_slots_to_pick = 11
            else:
                interval = 20
                # Standard departments.
                # Range: 15 to 20 slots
                min_slots_to_pick = 15
                max_slots_to_pick = 20

            # Generate ALL possible slots (integers) for the day (9:00 to 17:00)
            all_possible_minutes = list(range(540, 1020, interval))

            # Ensure we don't try to pick more than exists (safety check)
            max_limit = len(all_possible_minutes)

            # Pick unique positions for this department
            dept_positions = random.sample(positions, 3)

            # 3. GENERATE 3 DOCTORS
            for i in range(3):
                first = random.choice(first_names)
                last = random.choice(last_names)

                # Determine how many slots THIS doctor gets
                num_slots = random.randint(min_slots_to_pick, max_slots_to_pick)

                # Use min() to ensure we never ask for more slots than mathematically possible
                final_count = min(num_slots, max_limit)

                # Sample the minutes
                chosen_minutes = random.sample(all_possible_minutes, k=final_count)

                # SORT numerically (fixes the 9:00 vs 10:00 issue)
                chosen_minutes.sort()

                # Convert to strings
                formatted_slots = []
                for m in chosen_minutes:
                    hours = m // 60
                    mins = m % 60
                    formatted_slots.append(f"{hours}:{mins:02d}")

                # Write Row
                writer.writerow({
                    "Name": f"Dr. {first} {last}",
                    "Position": dept_positions[i],
                    "Department": dept,
                    "Available Time Slots": ";".join(formatted_slots)
                })

    print(f"Success! Generated {len(departments) * 3} doctors.")
    print("General Medicine doctors now have 20+ slots. Other departments have 15+ slots.")


# --- RUN ---
generate_hospital_data()

