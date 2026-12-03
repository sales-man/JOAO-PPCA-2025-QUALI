#from head import checkup
#import control
#import commands
from PyQt6 import  uic,QtWidgets
from datetime import datetime
from PyQt6.QtWidgets import QTableWidgetItem
import locale
from PyQt6.QtWidgets import QLineEdit

##########################################################################
##	Circuit Map 3x3 (minimal possible for 2D visualization with led's)	##
##																		##
##		 --A-- --B-- 													##
##		|     |     |													##
##		C     D     E													##
##		|     |     |													##
##		 --F-- --G-- 													##
##		|     |     |													##
##		H     I     J													##
##		|     |     |													##
##		 --L-- --M-- 													##
##																		##
##########################################################################


#############################
##__execution code__begin__##

#map = control.createMap(0, '3x3', [17, 26, 27, 16, 22])
#control.checkupLedOn(map)
#control.checkupLedBlink(map)
#control.route(map, 0)

destinos = ""
alg = ""
sequencial = ""
seq_custo = ""
otimizado = ""
otim_custo = ""
status = "x"

app=QtWidgets.QApplication([])

tela_debob = uic.loadUi("tela_debob.ui")

def exec_tela_debob():

    
    #  Obter o índice da chave seletora
    indice_alg = tela_debob.comboBoxAlg.currentIndex()        
    # Obter o valor da chave seletora
    nome_alg = tela_debob.comboBoxAlg.itemText(indice_alg)


    tela_debob.botao_calcular.clicked.connect(exec_calcular)
    tela_debob.botao_iniciar.clicked.connect(exec_iniciar)
    tela_debob.botao_parar.clicked.connect(exec_parar)
    tela_debob.show()

def exec_calcular(destinos):
    tela_debob.lineEditStatus.setText("Calculou!!")
    alg = tela_debob.comboBoxAlg.currentText()
    destinos = tela_debob.lineEditDestinos.text()
    #sequencial = tela_debob.lineEditSequencial.text()
    #seq_custo = tela_debob.lineEditSeqCusto.text()
    #otimizado = tela_debob.lineEditOtimizado.text()
    #otim_custo = tela_debob.lineEditOtimCusto.text()
    status = tela_debob.lineEditStatus.text()
    #sequencial, seq_custo, otimizado, otim_custo = control.salesman(destinos)
    #print(sequencial)
    #print(seq_custo)
    #print(otimizado)
    #print(otim_custo)
    #control.salesman(destinos)

    string_list = [str(element) for element in otimizado]
    delimiter = ", "
    otimizado_string = delimiter.join(string_list)

    tela_debob.lineEditSequencial.setText(sequencial)
    tela_debob.lineEditSeqCusto.setText(seq_custo)
    tela_debob.lineEditOtimizado.setText(otimizado_string)
    tela_debob.lineEditOtimCusto.setText(str(otim_custo))
    #tela_debob.lineEditStatus.setText(status)
    


def exec_iniciar():
    tela_debob.lineEditStatus.setText("Iniciou!!")
    commands.lineFollow()

def exec_parar():
    tela_debob.lineEditStatus.setText("Parou!!")
    exit()
    

def executar_telas():
    exec_tela_debob()
    app.exec()

executar_telas()
#control.salesman("a, f, h, m")

#tela_debob.botao_voltar.clicked.connect(voltar_tela_adm_cadastro_atualiza_professores)



# A -> B -> E -> J -> M -> L -> H -> C
#fullEdge()

#turnoff()

##___execution code___end__##
#############################