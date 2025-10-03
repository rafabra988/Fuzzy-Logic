import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

v_score = np.arange(0,1001,1)
v_valor = np.arange(10000,300001,1)
v_parcelas = np.arange(1,97,1)

score = ctrl.Antecedent(v_score,'score')
valor = ctrl.Antecedent(v_valor, 'valor')
parcelas = ctrl.Antecedent(v_parcelas, 'parcelas')

risco = ctrl.Consequent(np.arange(0,11,0.5), 'risco')

score['baixo'] = fuzz.zmf(v_score, 250, 400)
score['medio'] = fuzz.trapmf(v_score,[250, 400,650,800])
score['alto'] = fuzz.smf(v_score, 650,800)

valor['baixo'] = fuzz.zmf(v_valor, 50000, 100000)
valor['medio'] = fuzz.trapmf(v_valor, [50000, 100000, 150000, 200000])
valor['alto'] = fuzz.smf(v_valor, 150000, 200000)

parcelas['baixa'] = fuzz.zmf(v_parcelas, 29, 31)
parcelas['media'] = fuzz.trapmf(v_parcelas,[24, 31,50,60])
parcelas['alta'] = fuzz.smf(v_parcelas, 50,60)

risco['baixo'] = fuzz.zmf(risco.universe, 2.5, 4)
risco['medio'] = fuzz.trapmf(risco.universe, [2.5, 4, 6, 8])
risco['alto'] = fuzz.smf(risco.universe, 6, 8)

valor.view()
score.view()
parcelas.view()
risco.view()



regra1 = ctrl.Rule(score['baixo'] & valor['baixo'] & parcelas['baixa'], risco['baixo'])
regra2 = ctrl.Rule(score['baixo'] & valor['baixo'] & parcelas['media'], risco['baixo'])
regra3 = ctrl.Rule(score['baixo'] & valor['baixo'] & parcelas['alta'], risco['medio'])
regra4 = ctrl.Rule(score['baixo'] & valor['medio'] & parcelas['baixa'], risco['medio'])
regra5 = ctrl.Rule(score['baixo'] & valor['medio'] & parcelas['media'], risco['alto'])
regra6 = ctrl.Rule(score['baixo'] & valor['medio'] & parcelas['alta'], risco['alto'])
regra7 = ctrl.Rule(score['baixo'] & valor['alto'] & parcelas['baixa'], risco['alto'])
regra8 = ctrl.Rule(score['baixo'] & valor['alto'] & parcelas['media'], risco['alto'])
regra9 = ctrl.Rule(score['baixo'] & valor['alto'] & parcelas['alta'], risco['alto'])

regra10 = ctrl.Rule(score['medio'] & valor['baixo'] & parcelas['baixa'], risco['baixo'])
regra11 = ctrl.Rule(score['medio'] & valor['baixo'] & parcelas['media'], risco['baixo'])
regra12 = ctrl.Rule(score['medio'] & valor['baixo'] & parcelas['alta'], risco['baixo'])
regra13 = ctrl.Rule(score['medio'] & valor['medio'] & parcelas['baixa'], risco['baixo'])
regra14 = ctrl.Rule(score['medio'] & valor['medio'] & parcelas['media'], risco['medio'])
regra15 = ctrl.Rule(score['medio'] & valor['medio'] & parcelas['alta'], risco['medio'])
regra16 = ctrl.Rule(score['medio'] & valor['alto'] & parcelas['baixa'], risco['medio'])
regra17 = ctrl.Rule(score['medio'] & valor['alto'] & parcelas['media'], risco['alto'])
regra18 = ctrl.Rule(score['medio'] & valor['alto'] & parcelas['alta'], risco['alto'])

regra19 = ctrl.Rule(score['alto'] & valor['baixo'] & parcelas['baixa'], risco['baixo'])
regra20 = ctrl.Rule(score['alto'] & valor['baixo'] & parcelas['media'], risco['baixo'])
regra21 = ctrl.Rule(score['alto'] & valor['baixo'] & parcelas['alta'], risco['baixo'])
regra22 = ctrl.Rule(score['alto'] & valor['medio'] & parcelas['baixa'], risco['baixo'])
regra23 = ctrl.Rule(score['alto'] & valor['medio'] & parcelas['media'], risco['baixo'])
regra24 = ctrl.Rule(score['alto'] & valor['medio'] & parcelas['alta'], risco['medio'])
regra25 = ctrl.Rule(score['alto'] & valor['alto'] & parcelas['baixa'], risco['medio'])
regra26 = ctrl.Rule(score['alto'] & valor['alto'] & parcelas['media'], risco['medio'])
regra27 = ctrl.Rule(score['alto'] & valor['alto'] & parcelas['alta'], risco['medio'])

analise_financiamente = ctrl.ControlSystem([regra1, regra2, regra3, regra4, regra5, regra6, regra7, regra8, regra9,
                                          regra10, regra11, regra12, regra13, regra14, regra15, regra16, regra17,
                                          regra18, regra19, regra20, regra21, regra22, regra23, regra24, regra25,
                                          regra26, regra27])

financiamento = ctrl.ControlSystemSimulation(analise_financiamente)

financiamento.input['score'] = 707
financiamento.input['valor'] = 38000
financiamento.input['parcelas'] = 24
financiamento.compute()

print(financiamento.output['risco'])

score.view(sim = financiamento)
valor.view(sim = financiamento)
parcelas.view(sim = financiamento)
risco.view(sim = financiamento)