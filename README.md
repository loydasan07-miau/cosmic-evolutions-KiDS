# cosmic-evolutions-KiDS
This code analyzes how the star formation rate of galaxies develops depending on the star mass at 3 different redshift ranges, those being:
(z1 >= 0.02) & (z1 < 0.1)
(z1 >= 0.1) & (z1 <= 0.2)
(z1 >= 0.2) & (z1 <= 0.3)

This code in particular uses the fits file in this link of the Kilo Degree Survey, https://kids.strw.leidenuniv.nl/DR4/stellarpopulations.php 
Their own read me file can be found: https://kids.strw.leidenuniv.nl/DR4/data_files/README_catalog_starpop_KiDS-DR4_spec_GaZNet.txt 

There are many versions that can be analyzed in the fits file, in this code the BC03 version was observed. Sinnce the BC03 version was used, the main columns to this code are:                  Description: 
'best.stellar.m_star_BC03_GaZNet_NE'       The best Stellar Mass values in the BC03 version used in the x axis of this analysis 
'SFR_BEST_BC03_GaZNet_NE'                  The best Star Formation Rate in the BC03 version used in the y axis of this analysis 
'spec_z'                                   The column name of redshift, which was the z variable of this data and can be used in version other than BC03

Use of indicies: 
The indicies were used in this analysis to remove main outliers from the plots, creating a better representation of the main cluster of galaxies which was the observation that was being made. The numpy library was used, with indicies = np.where(np.array(######) >/</= #) [0] being the method of approach. 

Plotting the graph: 
Since the Kilo Degree Survey Data Release contained many galaxies, there was a need to decrease the size and transparency of the plots: 
s changed the size of each galaxy in the plot 
alpha changed the transparency of each galaxy in the plot 

There was a need to change the x scale for each plot to be easier to read. 
Xscale was changed with: plt.xscale('log',base=10)
