print("=======================================================")
print("         SIMPLE HIGH-SCHOOL ROCKET DESIGNER            ")
print("=======================================================")

# Take input from the user for the satellite mass
payload = float(input("Enter the mass of your satellite/payload (in kg): "))

# Simple Rule: Let's assume one standard rocket stage can push 500 kg of payload to space.
# It requires 4000 kg of fuel and weighs 500 kg in structural metal deadweight.
stage_payload_capacity = 500.0
fuel_per_stage = 4000.0
structure_per_stage = 500.0

print("\n--- Running Launch Calculations ---")

# Step 1: Calculate how many stages are needed using basic division
# If payload is 1000 kg, 1000 / 500 = 2 stages!
if payload <= 0:
    print("Error: Payload mass must be greater than 0.")
else:
    # Calculate stages needed (and round up if there is a remainder)
    raw_stages = payload / stage_payload_capacity
    import math
    num_stages = math.ceil(raw_stages)
    
    # Step 2: Calculate total fuel and structure using basic multiplication
    total_fuel = num_stages * fuel_per_stage
    total_structure = num_stages * structure_per_stage
    total_liftoff_mass = payload + total_fuel + total_structure
    
    # Step 3: Print the straightforward results
    print(f"To get a {payload:.2f} kg satellite into outer space:")
    print(f"-> You will need: {num_stages} Rocket Stage(s)")
    print(f"-> Total Fuel Needed: {total_fuel:.2f} kg")
    print(f"-> Total Metal Structure Weight: {total_structure:.2f} kg")
    print(f"-> Total Rocket Weight on Launchpad: {total_liftoff_mass:.2f} kg")
    print("=======================================================")
