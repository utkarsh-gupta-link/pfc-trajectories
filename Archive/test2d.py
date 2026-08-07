#
# PFC2D Simulation Example: Simple Gravity Settling
#
# This script demonstrates the basic steps of a PFC2D simulation:
# 1. Importing the Itasca module.
# 2. Creating a new model.
# 3. Setting up geometry (walls).
# 4. Generating particles (balls).
# 5. Defining material properties and contact model.
# 6. Applying a force (gravity).
# 7. Cycling the model to a stable state.
# 8. Saving and plotting the results.
#

# Step 1: Import the Itasca Python module
# This is the essential bridge between your Python script and the PFC software.
import itasca as it

def main():
    """
    Main function to execute the simulation.
    """
    # Step 2: Clear any existing model and start a new one.
    # This ensures a clean slate for the new simulation.
    it.command("new")

    # Step 3: Create the geometry.
    # We will create a simple 'box' with walls to contain the particles.
    # In PFC2D, walls are line segments.
    # The 'wall create' command defines each wall with two points (x, y)
    # and a width, which is set to 'auto'.
    it.command("wall create id 1 point -1 0 point 1 0") # Bottom wall
    it.command("wall create id 2 point -1 0 point -1 2") # Left wall
    it.command("wall create id 3 point 1 0 point 1 2") # Right wall

    # Step 4: Generate the particles.
    # 'ball generate' creates a specified number of circular particles (balls)
    # within a defined region. We use a uniform distribution for radius
    # and a box for the generation region.
    # The command is run twice to create two batches of balls.
    it.command("ball generate num 1500 radius 0.01 0.015 distribution box -0.9 0.9 0.1 1.9")
    it.command("ball generate num 1500 radius 0.015 0.02 distribution box -0.9 0.9 0.1 1.9")

    # Step 5: Define material properties and the contact model.
    # The 'linear' contact model is a simple choice for this example.
    # It requires normal (kn) and shear (ks) stiffness and a friction coefficient.
    it.command("""
        contact cmodel assign linear
        contact property kn 2e5 ks 2e5 friction 0.5
    """)
    # We also assign a density to the balls for gravity calculations.
    it.command("ball property density 2500")

    # Step 6: Apply gravity.
    # We set the gravitational acceleration in the y-direction.
    it.command("gravity 0 -9.81")

    # Step 7: Cycle the model to a stable state.
    # 'model solve' runs the simulation. The command stops when the system
    # reaches a mechanically stable state, meaning the unbalanced force ratio
    # is below a specified limit.
    it.command("model solve")

    # Step 8: Save and plot the results.
    # 'model save' creates a save file of the current state.
    # 'plot show' displays the graphical representation of the model.
    it.command("model save 'gravity_settling.pfc2d'")
    it.command("plot show")

    print("PFC2D simulation completed successfully.")

# Run the main function when the script is executed.
if __name__ == "__main__":
    main()
