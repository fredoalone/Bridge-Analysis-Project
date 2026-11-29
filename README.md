# Bridge-Analysis-Project

1. Introduction

This project investigates and analyses the strain and acceleration data collected at the Vaenersborg Bridge in Sweden. The objective is to look at the fluctuations in the data and spot any anomalous changes in strain and acceleration, building on the knowledge acquired in the Python Intermediate course at ReDi School of Digital Integration.
The data for this task were obtained from Zenodo and are published by Leander et al. (2023). The dataset consists of 64 CSV files of bridge openings. From the 64 files, I selected 6, 5 of which were selected at random and one of which (as per Leander et al. 2023) had a large amount of damage.
The Leander et al. (2023) research is a holistic study of structural damage, and my scope of work is simply to identify and compare any unusual strain and acceleration changes. 

2. Methodology

2.1. Data Collection

The original dataset for this project was downloaded from Zenodo and contains 64 CSV recordings of bridge sensor measurements. 
For this project, I selected six CSV files recorded on different dates. These recording were chosen at random alongside with the recording on March 9, 2023 where Leander et al. (2023) examined and recorded a structural fracture.

2.2. Data Loading and Testing 

i. With the help of the csv library and DictReader, I was able to open and read the CSV files. 
ii. The analysis focuses on six strain sensors (SG5–SG10) and five acceleration sensors (A1–A5).
iii. The program reads the measurements row by row and checks whether any of the required sensor values are missing. Valid measurements are converted into floating-point numbers and stored in separate Python lists for each sensor.
iv. With the help of ChatGPT, I also used try and except statements to handle non-numerical measurements and prevent the program from stopping when invalid numerical data are encountered.
v. The timestamps were converted using Python's datetime library to make it possible to display the measurements against time due to the long format of the timestamp and to avoid overcrowding the axes. 
vi. This was all created in one Python script called main.py

2.3. Calculations 

I also performed statistical calculations to provide a basic understanding of the strain and acceleration measurements. These calculations included minimum and maximum measurements, average measurements, total measurements, and the number of valid and missing recordings. 

2.4. Data Visualisation

i. I created a separate Python file and named it graphs.py and used the matplotlib library in Python to visualise the strain and acceleration measurements against time/timestamps.
ii. 2 functions were created to visualize the results against time. One function was created for acceleration measurements and the other for strain measurements, both against time. 
iii. The graphs visualise and explain how the measurements change over time. They also make it easier to observe fluctuations, sudden changes, and differences at different timestamps. 

2.5. Calculation of Thresholds and Strain and Acceleration Checks 

i. I applied OOP by creating a separate Python file named bridge_oop.py, which contained a class called AbnormalBehaviour. 
ii. This class is meant to calculate the experimental thresholds and find abnormal changes in the strain and acceleration measurements. 
iii. I established a reference strain difference factor of 2.5 and a reference acceleration difference factor of 4.0. 
iv. I used the results from the first CSV file, which was from February 20, 2023 (2023_02_20T03_10_53.csv) to obtain the threshold and then compared the other 5 files to this threshold found in the February 20, 2023 file. 
v. I also selected strain_list_10 and acceleration_list_5 due to time constraints and discovered their thresholds. 
vi. SG10 threshold = 100.20, A5 Threshold = 0.24804. 
vii. These values and factors were chosen for the purpose of the project and are not established or published structural safety limits. 

3.0. Conclusion 

The project is a good example of the application of a number of the Python concepts we've looked at in the Intermediate Python course. It makes use of CSV files, lists, loops, conditionals, functions, exception handling, data visualization, importing modules, and OOP.

4.0 References 
1.  KTH-Zenodo community URL: https://doi.org/10.5281/zenodo.8300495
2.  John Leander, Jacob Nyman, Raid Karoumi, Peter Rosengren, Gunnar Johansson. Dataset for damage detection retrieved from a monitored bridge pre and post verified damage. Volume 51, 2023, 109729, ISSN 2352-3409, https://doi.org/10.1016/j.dib.2023.109729. (https://www.sciencedirect.com/science/article/pii/S2352340923008004)
3.  NB: OpenAI was used for brainstorming, drafting, and clarifying ideas for this project.   
