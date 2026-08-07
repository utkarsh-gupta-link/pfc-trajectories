I will tell you the entire workflow for my research Project. 
My research project is to do the stochastic modeling of rockfall using the software PFC6.0 and study it
1. using MATLAB
a. Create 500,000 values of COR using the mean as 0.4101 and std dev as 0.04101 and store them in a cor.txt file with each line containing one value. All the 500,000 values of COR will be passed into a formula to find the value of respective damping ratio and that will be saved into a dpRat.txt file with each line containing one value.
b. Create 30,000 values of radius using the mean and std dev values and store them in a rad.txt file with each line containing one value. All the values of radii will be passed into a formula to find the value of respective mass using the value of density and height of cylinder for volume calculation. And all these values  will be saved into a dpRat.txt file with each line containing one value.
c. create 30,000 values of initial horizontal velocities using the mean and std dev values and store them in a IniVelo.txt file with each line containing one value.


3. Running PFC2d 6.0
d. one value each will be taken from the mass.txt file, IniVelo.txt file and the dpRat.txt file and combined they will be called one instance.
e. One rockfall simulation will be run using this instance and the values of mass and inivelo are constant so they won't change throughout the run of the simulation. 
f. However after every bounce, we will update the contact cmat properties by changing the damping ratio to that of the next line. So if there are 18 bounces per simulation of an instance, 19 of the dp_ratio will be used. 
g. I also have to be tracking through variables which value of the file has been used per instance so that during the next simulation, the subsequent values are used. 
h. I will be exporting the history data of positions, velocities,and spin and naming it accordingly with number. The history data will be used to calculate the max bounce height near the base of the mountain(at the road), the total energy it will possess, and the runout distance of the ball from the mountain's base.  
i. steps d-i will be repeated 12000 times using the .txt files to make as many unique instances (not using any previously used values). 

4. 
j. all the history data will be combined in a particular manner to get the final results.