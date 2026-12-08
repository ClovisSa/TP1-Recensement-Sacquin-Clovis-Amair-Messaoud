import csv
table=[]
aglo_total=[]
aglo_immediate_2008=[]
auxerre={}

ville=['Appoigny','Auxerre','Monéteau','Saint-Georges-sur-Baulche']




#2008
communes_2008=[]
with open('donnees_2008.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        communes_2008.append(row)

for x in ville:
    for i in communes_2008:
        if x in i:
            aglo_immediate_2008.append(i)
#print(aglo_immediate)


population_2008=[]

population_2008=[aglo_immediate_2008[i][9] for i in range(len(aglo_immediate_2008))]

#print(population_2008)

total_2008=0
for i in range(len(population_2008)):
    total_2008=int(population_2008[i])+total_2008
#print(total_2008)




#2016
aglo_immediate_2016=[]
communes_2016=[]
with open('donnees_2016.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        communes_2016.append(row)

for x in ville:
    for i in communes_2016:
        if x in i:
            aglo_immediate_2016.append(i)
#print(aglo_immediate)


population_2016=[]

population_2016=[aglo_immediate_2016[i][9] for i in range(len(aglo_immediate_2016))]

#print(population_2016)

total_2016=0
for i in range(len(population_2016)):
    total_2016=int(population_2016[i])+total_2016
#print(total_2016)




#Obtention des ID des communes
communes_id=[]
ID_commune=[]
with open('metadonnees_communes.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=';')
    for row in reader:
        communes_id.append(row)

for x in ville:
    for i in communes_id:
        if x in i:
            ID_commune.append(i)


ID_commune=[ID_commune[i][2] for i in range(len(ID_commune))]

#print(ID_commune)






#2021
aglo_immediate_2021=[]
communes_2021=[]
with open('donnees_2021.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=';')
    for row in reader:
        communes_2021.append(row)






for x in ID_commune:
    for i in communes_2021:
        if x in i:
            aglo_immediate_2021.append(i)
#print(aglo_immediate)


population_2021=[]

population_2021=[aglo_immediate_2021[i][5] for i in range(len(aglo_immediate_2021))]

#print(population_2021)

total_2021=0
for i in range(len(population_2021)):
    total_2021=int(population_2021[i])+total_2021
#print(total_2021)






#2023

aglo_immediate_2023=[]
communes_2023=[]
with open('donnees_2023.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=';')
    for row in reader:
        communes_2023.append(row)






for x in ville:
    for i in communes_2023:
        if x in i:
            aglo_immediate_2023.append(i)
#print(aglo_immediate)


population_2023=[]

population_2023=[aglo_immediate_2023[i][8] for i in range(len(aglo_immediate_2023))]

#print(population_2023)

total_2023=0
for i in range(len(population_2023)):
    total_2023=int(population_2023[i])+total_2023
#print(total_2023)







dates=[2008,2016,2021,2023]


A_pop=[total_2008,total_2016,total_2021,total_2023]

from matplotlib import pyplot as plt

plt.plot(dates,A_pop,color='b')
plt.scatter(dates,A_pop,color='b')
plt.title("Population dans l'aglo immediate")
plt.ylabel('Population')
plt.xlabel('Années')

plt.show()













