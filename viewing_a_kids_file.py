from astropy.table import Table 
#copy exactly what the file name is when initially downloaded. 
#there will be a z which will be the redshift range 
catalog = Table.read('/Users/loydasantos/Downloads/catalog_starpop_KiDS-DR4_spec_GaZNet.fits.gz')
#96270+96270+96269 will be the the rows in each band. 
#printing the first 5 rows of the catalog, you can change the value depending on how many rows you want to see. 
# print(catalog[:5]) undo # later 
print (catalog. colnames)
# print(catalog['best.stellar.m_star_BC03_GaZNet_NE'])  #this one is clean consistency #the x axis
# print(catalog['SFR_BEST_BC03_GaZNet_NE'])  #this one is also clean consistency. #the y axis

# print(catalog['best.stellar.m_star_BC03_GaZNet_NE'][:10]) == mstarbin1 #this is the first value of the x axis
# print(catalog['SFR_BEST_BC03_GaZNet_NE'][:10])  == sfrbin1 #this is the first value of the y axis

import matplotlib.pyplot as plt 
import numpy as np
x1 = catalog['best.stellar.m_star_BC03_GaZNet_NE']#[:96270]
y1 = catalog['SFR_BEST_BC03_GaZNet_NE']#[:96270]
z1 = catalog['spec_z']
#this section is what is removing the irrelevant data that is causing the plot to be messy 

sfrbin = catalog['SFR_BEST_BC03_GaZNet_NE'] #this is the parameter that needs to be cleaned for the graph to appear nicer
indicies = np.where(np.array(sfrbin) > -3)[0] #this is the condition that is removing the irrelevant data
y1 = y1[indicies] #now the y axis only contains the relevant data
x1 = x1[indicies] #now the x axis only contains the relevant data
z1 = z1[indicies] #now the z axis only contains the relevant data
print (indicies)
print(sfrbin) # this is the data without the redbins, so it only contains the two variables so far

#beginning to create the z bins for the z>=0.02 and z<0.1 plot, this is the redshift range that we are interested in for this bind.
zbinindicies = np.where((z1 >= 0.02) & (z1 < 0.1))[0] #there is a zero to demonstrate the need of only the first element of the array 
y1z = y1[zbinindicies]
x1z = x1[zbinindicies]
z1z = z1[zbinindicies]
print(zbinindicies)

#plt.scatter(x1, y1, z1) 
plt.scatter(x1z, y1z, s=5,linewidths=0, alpha=0.5) #this is the scatter plot with the z values as the color and the alpha is the transparency of the points
plt.xlabel('Stellar Mass')
plt.ylabel('Star Formation Rate')
plt.title('Stellar Mass vs Star Formation Rate z>=0.02 and z<0.1')
plt.xscale('log',base=10) #this is the log scale for x 
plt.savefig('stellar_mass_vs_sfrbin1.png') #this is saving the figure as a png file
plt.show()



#beginning to create the z bins for the z>=0.1 and z<=0.2 plot, this is the redshift range that we are interested in for this bin.
zbinindicies = np.where((z1 >= 0.1) & (z1 <= 0.2))[0] #there is a zero to demonstrate the need of only the first element of the array 
y1zbin2 = y1[zbinindicies]
x1zbin2 = x1[zbinindicies]
z1zbin2 = z1[zbinindicies]
print(zbinindicies)

#plt.scatter(x1, y1, z1) 
plt.scatter(x1zbin2, y1zbin2, s=5,linewidths=0, alpha=0.5) #this is the scatter plot with the z values as the color and the alpha is the transparency of the points
plt.xlabel('Stellar Mass')
plt.ylabel('Star Formation Rate')
plt.title('Stellar Mass vs Star Formation Rate z>=0.1 and z<=0.2')
plt.xscale('log',base=10) #this is the log scale for x 
plt.savefig('stellar_mass_vs_sfrbin2.png') #this is saving the figure as a png file
plt.show()

#the third and final z bin that needs to be created to begin observing the galaxy formation throughout time 
#beginning to create the z bins for the z>=0.1 and z<=0.2 plot, this is the redshift range that we are interested in for this bin.
zbinindicies = np.where((z1 >= 0.2) & (z1 <= 0.3))[0] #there is a zero to demonstrate the need of only the first element of the array 
y1zbin3 = y1[zbinindicies]
x1zbin3 = x1[zbinindicies]
z1zbin3 = z1[zbinindicies]
print(zbinindicies)

#plt.scatter(x1, y1, z1) 
plt.scatter(x1zbin3, y1zbin3, s=5,linewidths=0, alpha=0.5) #this is the scatter plot with the z values as the color and the alpha is the transparency of the points
plt.xlabel('Stellar Mass')
plt.ylabel('Star Formation Rate')
plt.title('Stellar Mass vs Star Formation Rate z>=0.2 and z<=0.3')
plt.xscale('log',base=10) #this is the log scale for x 
plt.savefig('stellar_mass_vs_sfrbin3.png') #this is saving the figure as a png file
plt.show()