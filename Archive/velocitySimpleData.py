import itasca as it
import matplotlib.pyplot as plt

it.command("python-reset-state false")

# --- 1. Set up the PFC Model ---
it.command("""
    model new
    model domain extent -10 10

    contact cmat default model linear property kn 1.0e6 dp_nratio 0.2

    wall create vertices -10 0 10 0
    ball create radius 1.0 position 0 5 id 1
    ball attribute density 100.0
    model gravity 10.0
    model solve time 35.0
""")

# --- 2. Prepare for Data Collection ---
the_ball = it.ball.find(1)

time_history = list()
velocity_history = list()
energy_history = list()

# --- 3. Define the Callback Function ---
def record_ball_data():
    if the_ball and the_ball.valid():
        current_time = it.mech_age()

        # --- FIX WAS HERE ---
        # The.vel() method MUST be called with parentheses ()
        # to get the velocity vector.
        vel_vec = the_ball.vel()
        velocity_magnitude = (vel_vec.x**2 + vel_vec.y**2)**0.5

        # --- AND FIX WAS HERE ---
        # The.mass() method MUST also be called with parentheses ()
        # to get the mass value.
        mass = the_ball.mass()

        kinetic_energy = 0.5 * mass * (velocity_magnitude**2)

        time_history.append(current_time)
        velocity_history.append(velocity_magnitude)
        energy_history.append(kinetic_energy)

# --- 4. Run the Simulation with the Callback ---
it.set_callback('record_ball_data', -11.0)

print("Running simulation and recording data...")
it.command("model solve time 5.0")

it.remove_callback('record_ball_data')
print("Simulation complete. Data has been recorded.")

# --- 5. Analyze and Plot the Results ---
print("\nFirst 5 data points:")
for i in range(min(5, len(time_history))):
    print(f"Time: {time_history[i]:.4f}, Velocity: {velocity_history[i]:.4f}, KE: {energy_history[i]:.4f}")

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)

ax1.plot(time_history, velocity_history, label='Velocity')
ax1.set_ylabel('Velocity Magnitude (m/s)')
ax1.set_title('Disk Velocity and Kinetic Energy vs. Time')
ax1.grid(True)
ax1.legend()

ax2.plot(time_history, energy_history, label='Kinetic Energy', color='orange')
ax2.set_xlabel('Time (s)')
ax2.set_ylabel('Kinetic Energy (J)')
ax2.grid(True)
ax2.legend()

plt.tight_layout()
plt.show()