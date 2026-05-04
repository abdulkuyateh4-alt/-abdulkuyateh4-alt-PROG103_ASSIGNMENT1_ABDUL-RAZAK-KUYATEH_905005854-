"""
============================================================
  CLINIC QUEUE MANAGEMENT SYSTEM
  Limkokwing University of Creative Technology - Sierra Leone
  Faculty of Information and Communication Technology
  Semester 02 | March 2026 - July 2026
============================================================
"""

# ==================================================
#  CONSTANTS
# ==================================================
CLINIC_NAME   = "HealthFirst Community Clinic"
MAX_QUEUE     = 50
PRIORITY_TAGS = {"emergency": 1, "elderly": 2, "normal": 3}

# ==================================================
#  DATA STORE  (lists / dicts — no external DB)
# ==================================================
queue        = []   # list of patient dicts
served       = []   # patients already attended to
ticket_counter = 1  # auto-increment ticket number


# ==================================================
#  FUNCTION 1 – register_patient
#  Collects patient details and adds to queue
# ==================================================
def register_patient():
    global ticket_counter

    if len(queue) >= MAX_QUEUE:
        print("\n  [!] Queue is full. Please wait or come back later.")
        return

    print("\n  ── REGISTER NEW PATIENT ──")

    # --- collect name ---
    while True:
        name = input("  Full Name       : ").strip()
        if name:
            break
        print("  [!] Name cannot be empty.")

    # --- collect age ---
    while True:
        age_input = input("  Age             : ").strip()
        if age_input.isdigit() and 0 < int(age_input) < 130:
            age = int(age_input)
            break
        print("  [!] Please enter a valid age (1–129).")

    # --- collect gender ---
    while True:
        gender = input("  Gender (M/F)    : ").strip().upper()
        if gender in ("M", "F"):
            break
        print("  [!] Enter M or F.")

    # --- collect complaint ---
    while True:
        complaint = input("  Main Complaint  : ").strip()
        if complaint:
            break
        print("  [!] Complaint cannot be empty.")

    # --- auto-assign priority ---
    priority = assign_priority(age, complaint)

    patient = {
        "ticket"    : ticket_counter,
        "name"      : name,
        "age"       : age,
        "gender"    : "Male" if gender == "M" else "Female",
        "complaint" : complaint,
        "priority"  : priority,
        "status"    : "Waiting",
    }

    # insert by priority (lower number = higher priority)
    inserted = False
    for i, p in enumerate(queue):
        if patient["priority"] < p["priority"]:
            queue.insert(i, patient)
            inserted = True
            break
    if not inserted:
        queue.append(patient)

    ticket_counter += 1

    print(f"\n  Patient registered successfully!")
    print(f"     Ticket No : #{patient['ticket']}")
    print(f"     Priority  : {priority_label(priority)}")
    print(f"     Position  : {queue.index(patient) + 1} in queue")


# ==================================================
#  FUNCTION 2 – assign_priority
#  Returns a numeric priority based on age & complaint
# ==================================================
def assign_priority(age: int, complaint: str) -> int:
    """
    Rules:
      1 = Emergency  → keyword match in complaint
      2 = Elderly    → age >= 65
      3 = Normal     → everyone else
    """
    emergency_keywords = [
        "chest pain", "difficulty breathing", "unconscious",
        "severe bleeding", "stroke", "heart attack", "accident",
        "fracture", "poisoning", "seizure", "high fever"
    ]
    complaint_lower = complaint.lower()

    for keyword in emergency_keywords:
        if keyword in complaint_lower:
            return PRIORITY_TAGS["emergency"]

    if age >= 65:
        return PRIORITY_TAGS["elderly"]

    return PRIORITY_TAGS["normal"]


# ==================================================
#  FUNCTION 3 – priority_label  (helper)
# ==================================================
def priority_label(priority: int) -> str:
    labels = {1: "EMERGENCY", 2: "ELDERLY", 3: "Normal"}
    return labels.get(priority, "Unknown")


# ==================================================
#  FUNCTION 4 – view_queue
#  Displays all patients currently waiting
# ==================================================
def view_queue():
    print("\n  ── CURRENT QUEUE ──")

    if not queue:
        print("  (Queue is empty)")
        return

    header = f"  {'Pos':<5}{'Ticket':<9}{'Name':<22}{'Age':<6}{'Gender':<9}{'Priority':<15}{'Complaint'}"
    print(header)
    print("  " + "─" * 85)

    for pos, p in enumerate(queue, start=1):
        print(
            f"  {pos:<5}#{p['ticket']:<8}{p['name']:<22}{p['age']:<6}"
            f"{p['gender']:<9}{priority_label(p['priority']):<15}{p['complaint']}"
        )

    print(f"\n  Total waiting: {len(queue)} patient(s)")


# ==================================================
#  FUNCTION 5 – call_next_patient
#  Serves the first patient in the queue
# ==================================================
def call_next_patient():
    print("\n  ── CALL NEXT PATIENT ──")

    if not queue:
        print("  (No patients in queue)")
        return

    patient = queue.pop(0)
    patient["status"] = "Served"
    served.append(patient)

    print(f"\n  Now serving:")
    print(f"     Ticket No  : #{patient['ticket']}")
    print(f"     Name       : {patient['name']}")
    print(f"     Age/Gender : {patient['age']} / {patient['gender']}")
    print(f"     Complaint  : {patient['complaint']}")
    print(f"     Priority   : {priority_label(patient['priority'])}")

    if queue:
        next_p = queue[0]
        print(f"\n  Next in line: {next_p['name']} (Ticket #{next_p['ticket']})")


# ==================================================
#  FUNCTION 6 – search_patient
#  Search by ticket number or name
# ==================================================
def search_patient():
    print("\n  ── SEARCH PATIENT ──")
    term = input("  Enter Ticket # or Name: ").strip().lower()

    results = []
    all_patients = queue + served

    for p in all_patients:
        if term == str(p["ticket"]) or term in p["name"].lower():
            results.append(p)

    if not results:
        print("  [!] No patient found.")
        return

    for p in results:
        print("\n  ─────────────────────────────────")
        print(f"  Ticket   : #{p['ticket']}")
        print(f"  Name     : {p['name']}")
        print(f"  Age      : {p['age']}")
        print(f"  Gender   : {p['gender']}")
        print(f"  Complaint: {p['complaint']}")
        print(f"  Priority : {priority_label(p['priority'])}")
        print(f"  Status   : {p['status']}")


# ==================================================
#  FUNCTION 7 – clinic_summary
#  Statistics report for the session
# ==================================================
def clinic_summary():
    print("\n  ── CLINIC SESSION SUMMARY ──")

    total_registered = len(queue) + len(served)
    total_served     = len(served)
    total_waiting    = len(queue)

    # count by priority
    emergency_count = sum(1 for p in served + queue if p["priority"] == 1)
    elderly_count   = sum(1 for p in served + queue if p["priority"] == 2)
    normal_count    = sum(1 for p in served + queue if p["priority"] == 3)

    print(f"\n  {'Clinic':<25}: {CLINIC_NAME}")
    print(f"  {'Total Registered':<25}: {total_registered}")
    print(f"  {'Total Served':<25}: {total_served}")
    print(f"  {'Still Waiting':<25}: {total_waiting}")
    print(f"\n  Breakdown by Priority:")
    print(f"    Emergency  : {emergency_count}")
    print(f"    Elderly    : {elderly_count}")
    print(f"    Normal     : {normal_count}")


# ==========================================================
#  FUNCTION 8 – display_menu  (UI helper)
# ===========================================================
def display_menu():
    print("\n" + "═" * 55)
    print(f"   {CLINIC_NAME}")
    print(f"   Queue Management System")
    print("═" * 55)
    print("   1. Register New Patient")
    print("   2. View Current Queue")
    print("   3. Call Next Patient")
    print("   4. Search Patient")
    print("   5. Clinic Session Summary")
    print("   6. Exit")
    print("─" * 55)


# ===========================================================
#  MAIN – entry point with loop
# ==============================================================
def main():
    print("\n" + "=" * 55)
    print("   Welcome to the Clinic Queue Management System")
    print("   Limkokwing University – Sierra Leone")
    print("=" * 55)

    while True:
        display_menu()
        choice = input("   Select option (1-6): ").strip()

        if choice == "1":
            register_patient()
        elif choice == "2":
            view_queue()
        elif choice == "3":
            call_next_patient()
        elif choice == "4":
            search_patient()
        elif choice == "5":
            clinic_summary()
        elif choice == "6":
            print("\n  Thank you for using the Clinic Queue System. Goodbye!\n")
            break
        else:
            print("  [!] Invalid option. Please enter a number between 1 and 6.")

        input("\n  Press Enter to continue...")


# =================================================
if __name__ == "__main__":
    main()