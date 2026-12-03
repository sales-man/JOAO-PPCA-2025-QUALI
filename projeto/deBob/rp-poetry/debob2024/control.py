from time import sleep
# from mapCircuit import *
# from router import *
import router
import mapping
import numpy as np
from python_tsp.exact import solve_tsp_brute_force
from python_tsp.exact import solve_tsp_branch_and_bound
from python_tsp.exact import solve_tsp_dynamic_programming
from python_tsp.heuristics import solve_tsp_lin_kernighan
from python_tsp.heuristics import solve_tsp_local_search
from python_tsp.heuristics import solve_tsp_record_to_record
from python_tsp.heuristics import solve_tsp_simulated_annealing


##########################################################################
##	Circuit Map 3x3 (minimal possible for 2D visualization with led's)	##
##																		##
##		 --A-- --B-- 			--A---B---C---D---E--					##
##		|     |     |			|	|	|	|	|	|					##
##		C     D     E			F	G	H	I	J	K					##
##		|     |     |			|	|	|	|	|	|					##
##		 --F-- --G-- 			--L---M---N---O---P--					##
##		|     |     |			|	|	|	|	|	|					##
##		H     I     J			Q	R	S	T	U	V					##
##		|     |     |			|	|	|	|	|	|					##
##		 --L-- --M-- 			--W---X---Y---Z---9--					##
##																		##
##########################################################################

#############################
##____global attributes____##

# mapLed = []

##____global attributes____##
#############################

# class Head:

distance_matrix = np.array([
    [0, 5, 5, 5, 10, 10, 10, 10, 10, 15, 15, 15],
    [5, 0, 10, 5, 5, 10, 10, 15, 10, 10, 15, 15],
    [5, 10, 0, 10, 15, 5, 10, 5, 10, 15, 10, 15],
    [5, 5, 10, 0, 10, 5, 5, 10, 5, 10, 10, 10],
    [10, 5, 15, 10, 0, 10, 5, 15, 10, 5, 15, 10],
    [10, 10, 5, 5, 10, 0, 5, 5, 5, 10, 10, 10],
    [10, 10, 10, 5, 5, 5, 0, 10, 5, 5, 10, 10],
    [10, 15, 5, 10, 15, 5, 10, 0, 10, 15, 5, 10],
    [10, 10, 10, 5, 10, 5, 5, 10, 0, 10, 5, 5],
    [15, 10, 15, 10, 5, 10, 5, 15, 10, 0, 10, 5],
    [15, 15, 10, 10, 15, 10, 10, 5, 5, 10, 0 ,5],
    [15, 15, 15, 10, 10, 10, 10, 10, 5, 5, 5, 0]	
])
a, b, c, d, e, f, g, h, i, j, l, m = 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11

path_string = "a, e, c, l, f"

letters = path_string.split(", ")
values = []
values2 = values

def salesman(destinos):
	letters2 = destinos.split(", ")

	for x in letters2:
		if x == "a":
			values.append(a)
		elif x == "b":
			values.append(b)
		elif x == "c":
			values.append(c)
		elif x == "d":
			values.append(d)
		elif x == "e":
			values.append(e)
		elif x == "f":
			values.append(f)
		elif x == "g":
			values.append(g)
		elif x == "h":
			values.append(h)
		elif x == "i":
			values.append(i)
		elif x == "j":
			values.append(j)
		elif x == "l":
			values.append(l)
		elif x == "m":
			values.append(m)
		else:
			print("_error_")

    # select = np.array[distance_matrix[a][a], distance_matrix[a][e], distance_matrix[a][c], distance_matrix[a][l], distance_matrix[a][f]]
    # select2 = np.array[[]]
	
	select3 = []
	select4 = []
	valor = 0

	for x in values:
		for y in values2:
			valor = 0
			select3.append(int(distance_matrix[x][y]))
			print(distance_matrix[x][y])
		print(select3)
		select4.append(select3)
		select3 = []
	print(select4)
	
	selected_matrix = np.array(select4)
	
	permutation, distance = solve_tsp_simulated_annealing(selected_matrix)
	print(permutation)
	print(distance)

	sequencial = destinos
	seqCusto = "x"
	otimizado = permutation
	otimCusto = distance

	return sequencial, seqCusto, otimizado, otimCusto

#    permutation, distance = solve_tsp_local_search(selected_matrix)
#    print(permutation)
#    print(distance)

#    permutation, distance = solve_tsp_lin_kernighan(selected_matrix)
#    print(permutation)
#    print(distance)

#    permutation, distance = solve_tsp_record_to_record(selected_matrix)
#    print(permutation)
#    print(distance)

#    permutation, distance = solve_tsp_dynamic_programming(selected_matrix)
#    print(permutation)
#    print(distance)

#    permutation, distance = solve_tsp_branch_and_bound(selected_matrix)
#    print(permutation)
#    print(distance)

#    permutation, distance = solve_tsp_brute_force(selected_matrix)
#    print(permutation)
#    print(distance)


##########################################
##########________METHODS________#########

def load():#not implemented, maybe insert the execution of createMap()

	return None

def createMap(mapType, tam, gpios):
	map = mapping.mapMaiden(mapType, tam, gpios)#U+1F918


	return map

# def checkup():#maybe a full checkup method implementation
#
# return null

def checkupLedOn(map):
	print("All LEDs light On")
	
	#17, 26, 27, 16, 22
	#createMap()

	#mapLed = map

	spotA = map[0]
	spotF = map[5]
	spotM = map[11]

	spotA[0].on()
	spotA[1].on()
	spotF[0].on()
	spotM[0].on()
	spotM[1].on()
	#to insert a interaction command
	sleep(4)

	spotA[0].off()
	spotA[1].off()
	spotF[0].off()
	spotM[0].off()
	spotM[1].off()
	sleep(2)

def checkupLedBlink(map):
	print("All LEDs blink once")

	spotA = map[0]
	spotF = map[5]
	spotM = map[11]

	spotA[0].on()
	spotA[1].on()
	spotF[0].on()
	spotM[0].on()
	spotM[1].on()
	#maybe insert a interaction command
	sleep(1)

	spotA[0].off()
	spotA[1].off()
	spotF[0].off()
	spotM[0].off()
	spotM[1].off()
	sleep(1)

def turnoff(map):#rewrite
	spotA = map[0]
	spotF = map[5]
	spotM = map[11]

	spotA[0].off()
	spotA[1].off()
	spotF[0].off()
	spotM[0].off()
	spotM[1].off()
	sleep(1)

def route(mapBob, algMethod):#to implement with switch case

	##########################
	##		algMethod		##
	##	Op.: 0 = fullEdge	##
	##	Op.: x = yyy		##
	##	Op.: k = zzz		##
	##	Op.: i = jjj		##
	##########################

	######################################
	##	 ALGMETHOD Op.: 0 = fullEdge 	##

	if algMethod == 0:
		spotsRow = router.fullEdge(mapBob)
		voyage(spotsRow)

		infiniteVoyage(spotsRow)#to remove	

	##	 ALGMETHOD Op.: 0 = fullEdge 	##
	######################################

def voyage(spotsRow):

	for spotIn in spotsRow:
		spotIn[0].on()
		blink(spotIn[1], 3)
		spotIn[0].off()

	print("Voyage Accomplished")

def infiniteVoyage(spotsRow):
	while True:
		voyage(spotsRow)

##############################
##		not_implemented		##

def forward():

	return None
def turnLeft():

	return None
def turnRight():

	return None
def backward():

	return None
def uTurn():

	return None
def obstacle():

	return None
def localizer():

	return None

##		not_implemented		##
##############################

# def route(startSpot, spotsRow, algMethod):#maybe without startSpot, only spotsRow
#
# return null

def blink(led, n):
	for i in range(n):
		led.on()
		sleep(1)
		led.off()
		sleep(1)

##########________METHODS________#########
##########################################
