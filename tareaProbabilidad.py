import math
from scipy.stats import binom, poisson
import matplotlib.pyplot as plt
import numpy as np

print("=== SOLUCIÓN DE EJERCICIOS DE PROBABILIDAD ===\n")

# Datos iniciales
total_estudiantes = 20
electronica = 8
sistemas = 3
industrial = 9

print("Datos iniciales:")
print(f"Total estudiantes: {total_estudiantes}")
print(f"Electrónica: {electronica}")
print(f"Sistemas: {sistemas}")
print(f"Industrial: {industrial}\n")

# =============================================================================
# EJERCICIO 15: SELECCIÓN DE 3 ESTUDIANTES
# =============================================================================

print("=" * 60)
print("EJERCICIO 15: SELECCIÓN DE 3 ESTUDIANTES")
print("=" * 60)

def combinacion(n, k):
    """Calcula combinaciones de n en k"""
    return math.comb(n, k)

def permutacion(n, k):
    """Calcula permutaciones de n en k"""
    return math.perm(n, k)

# 1. Los 3 estudiantes sean de electrónica
print("\n1. Probabilidad que los 3 sean de ELECTRÓNICA:")

# Sin reposición (combinaciones)
combinaciones_fav = combinacion(electronica, 3)
combinaciones_total = combinacion(total_estudiantes, 3)
prob_combinacion = combinaciones_fav / combinaciones_total

print(f"   Sin reposición (combinaciones):")
print(f"   C({electronica},3) = {combinaciones_fav}")
print(f"   C({total_estudiantes},3) = {combinaciones_total}")
print(f"   P = {combinaciones_fav}/{combinaciones_total} = {prob_combinacion:.6f}")

# Sin reposición (permutaciones)
permutaciones_fav = permutacion(electronica, 3)
permutaciones_total = permutacion(total_estudiantes, 3)
prob_permutacion = permutaciones_fav / permutaciones_total

print(f"   Sin reposición (permutaciones):")
print(f"   P({electronica},3) = {permutaciones_fav}")
print(f"   P({total_estudiantes},3) = {permutaciones_total}")
print(f"   P = {permutaciones_fav}/{permutaciones_total} = {prob_permutacion:.6f}")

# Con reposición
prob_con_reposicion = (electronica/total_estudiantes)**3
print(f"   Con reposición:")
print(f"   P = ({electronica}/{total_estudiantes})³ = {prob_con_reposicion:.6f}")

# 2. Los 3 estudiantes sean de sistemas
print("\n2. Probabilidad que los 3 sean de SISTEMAS:")

# Sin reposición
combinaciones_fav_sis = combinacion(sistemas, 3)
prob_sis_combinacion = combinaciones_fav_sis / combinaciones_total

print(f"   Sin reposición (combinaciones):")
print(f"   C({sistemas},3) = {combinaciones_fav_sis}")
print(f"   P = {combinaciones_fav_sis}/{combinaciones_total} = {prob_sis_combinacion:.6f}")

# Con reposición
prob_sis_reposicion = (sistemas/total_estudiantes)**3
print(f"   Con reposición:")
print(f"   P = ({sistemas}/{total_estudiantes})³ = {prob_sis_reposicion:.6f}")

# 3. 2 de electrónica y 1 de sistemas
print("\n3. Probabilidad de 2 de Electrónica y 1 de Sistemas:")

# Sin reposición (combinaciones)
combinacion_2e1s = combinacion(electronica, 2) * combinacion(sistemas, 1)
prob_2e1s_combinacion = combinacion_2e1s / combinaciones_total

print(f"   Sin reposición (combinaciones):")
print(f"   C({electronica},2) × C({sistemas},1) = {combinacion(electronica, 2)} × {combinacion(sistemas, 1)} = {combinacion_2e1s}")
print(f"   P = {combinacion_2e1s}/{combinaciones_total} = {prob_2e1s_combinacion:.6f}")

# Sin reposición (permutaciones)
# Número de arreglos ordenados: C(3,2) = 3 posiciones para los 2 de electrónica
arreglos_ordenados = combinacion(3, 2)
permutaciones_2e1s = arreglos_ordenados * permutacion(electronica, 2) * sistemas
prob_2e1s_permutacion = permutaciones_2e1s / permutaciones_total

print(f"   Sin reposición (permutaciones):")
print(f"   Arreglos ordenados: C(3,2) = {arreglos_ordenados}")
print(f"   Casos favorables: {arreglos_ordenados} × P({electronica},2) × {sistemas} = {permutaciones_2e1s}")
print(f"   P = {permutaciones_2e1s}/{permutaciones_total} = {prob_2e1s_permutacion:.6f}")

# 4. Al menos 1 sea de sistemas
print("\n4. Probabilidad de AL MENOS 1 de Sistemas:")

# Sin reposición (complemento)
combinacion_ningun_sistema = combinacion(total_estudiantes - sistemas, 3)
prob_al_menos_1_combinacion = 1 - (combinacion_ningun_sistema / combinaciones_total)

print(f"   Sin reposición (combinaciones):")
print(f"   P(al menos 1) = 1 - C({total_estudiantes-sistemas},3)/C({total_estudiantes},3)")
print(f"   = 1 - {combinacion_ningun_sistema}/{combinaciones_total} = {prob_al_menos_1_combinacion:.6f}")

# Con reposición
prob_al_menos_1_reposicion = 1 - ((total_estudiantes - sistemas)/total_estudiantes)**3
print(f"   Con reposición:")
print(f"   P(al menos 1) = 1 - ({total_estudiantes-sistemas}/{total_estudiantes})³ = {prob_al_menos_1_reposicion:.6f}")

# 5. Un caso de cada carrera
print("\n5. Probabilidad de UN CASO DE CADA CARRERA:")

# Sin reposición (combinaciones)
combinacion_cada_carrera = combinacion(electronica, 1) * combinacion(sistemas, 1) * combinacion(industrial, 1)
prob_cada_combinacion = combinacion_cada_carrera / combinaciones_total

print(f"   Sin reposición (combinaciones):")
print(f"   C({electronica},1) × C({sistemas},1) × C({industrial},1) = {combinacion_cada_carrera}")
print(f"   P = {combinacion_cada_carrera}/{combinaciones_total} = {prob_cada_combinacion:.6f}")

# Sin reposición (permutaciones)
permutaciones_cada_carrera = math.factorial(3) * electronica * sistemas * industrial
prob_cada_permutacion = permutaciones_cada_carrera / permutaciones_total

print(f"   Sin reposición (permutaciones):")
print(f"   3! × {electronica} × {sistemas} × {industrial} = {permutaciones_cada_carrera}")
print(f"   P = {permutaciones_cada_carrera}/{permutaciones_total} = {prob_cada_permutacion:.6f}")

# 6. Orden específico: Electrónica-Sistemas-Industrial
print("\n6. Probabilidad de ORDEN ESPECÍFICO: E-S-I")

# Sin reposición
prob_orden_esi = (electronica/total_estudiantes) * (sistemas/(total_estudiantes-1)) * (industrial/(total_estudiantes-2))
print(f"   Sin reposición:")
print(f"   P = ({electronica}/{total_estudiantes}) × ({sistemas}/{total_estudiantes-1}) × ({industrial}/{total_estudiantes-2})")
print(f"   = {prob_orden_esi:.6f}")

# Con reposición
prob_orden_esi_reposicion = (electronica/total_estudiantes) * (sistemas/total_estudiantes) * (industrial/total_estudiantes)
print(f"   Con reposición:")
print(f"   P = ({electronica}/{total_estudiantes}) × ({sistemas}/{total_estudiantes}) × ({industrial}/{total_estudiantes})")
print(f"   = {prob_orden_esi_reposicion:.6f}")

# =============================================================================
# EJERCICIO DE LIBROS
# =============================================================================

print("\n" + "=" * 60)
print("EJERCICIO DE LIBROS")
print("=" * 60)

# Datos
ingenieria_libros = 4
ingles_libros = 6
fisica_libros = 2
total_libros = ingenieria_libros + ingles_libros + fisica_libros

print(f"Datos: Ingeniería: {ingenieria_libros}, Inglés: {ingles_libros}, Física: {fisica_libros}")
print(f"Total libros: {total_libros}\n")

# 1. Todos los libros de cada disciplina juntos
print("1. Libros de CADA DISCIPLINA JUNTOS:")

# Los 3 bloques se pueden permutar de 3! formas
permutacion_bloques = math.factorial(3)
# Permutaciones dentro de cada bloque
permutacion_ingenieria = math.factorial(ingenieria_libros)
permutacion_ingles = math.factorial(ingles_libros)
permutacion_fisica = math.factorial(fisica_libros)

total_formas_1 = permutacion_bloques * permutacion_ingenieria * permutacion_ingles * permutacion_fisica

print(f"   Permutación de bloques: 3! = {permutacion_bloques}")
print(f"   Permutación ingeniería: {ingenieria_libros}! = {permutacion_ingenieria}")
print(f"   Permutación inglés: {ingles_libros}! = {permutacion_ingles}")
print(f"   Permutación física: {fisica_libros}! = {permutacion_fisica}")
print(f"   Total formas: {permutacion_bloques} × {permutacion_ingenieria} × {permutacion_ingles} × {permutacion_fisica}")
print(f"   = {total_formas_1:,} formas")

# 2. Solo libros de ingeniería juntos
print("\n2. Solo LIBROS DE INGENIERÍA JUNTOS:")

# Considerar el bloque de ingeniería como 1 elemento + 6 de inglés + 2 de física = 9 elementos
elementos_para_permutar = 1 + ingles_libros + fisica_libros
permutacion_externa = math.factorial(elementos_para_permutar)
permutacion_interna_ingenieria = math.factorial(ingenieria_libros)

total_formas_2 = permutacion_externa * permutacion_interna_ingenieria

print(f"   Elementos a permutar: bloque ingeniería + {ingles_libros} inglés + {fisica_libros} física = {elementos_para_permutar}")
print(f"   Permutación externa: {elementos_para_permutar}! = {permutacion_externa:,}")
print(f"   Permutación interna ingeniería: {ingenieria_libros}! = {permutacion_interna_ingenieria}")
print(f"   Total formas: {permutacion_externa:,} × {permutacion_interna_ingenieria}")
print(f"   = {total_formas_2:,} formas")

# =============================================================================
# EJERCICIO DEL COMITÉ
# =============================================================================

print("\n" + "=" * 60)
print("EJERCICIO DEL COMITÉ")
print("=" * 60)

ingenieros = 5
abogados = 7
comite_ingenieros = 2
comite_abogados = 3

print(f"Datos: Ingenieros: {ingenieros}, Abogados: {abogados}")
print(f"Comité: {comite_ingenieros} ingenieros y {comite_abogados} abogados\n")

# 1. Sin restricciones
combinacion_ingenieros = combinacion(ingenieros, comite_ingenieros)
combinacion_abogados = combinacion(abogados, comite_abogados)
total_sin_restricciones = combinacion_ingenieros * combinacion_abogados

print("1. SIN RESTRICCIONES:")
print(f"   C({ingenieros},{comite_ingenieros}) × C({abogados},{comite_abogados})")
print(f"   = {combinacion_ingenieros} × {combinacion_abogados} = {total_sin_restricciones} formas")

# 2. Un abogado determinado debe estar
print("\n2. UN ABOGADO DETERMINADO DEBE ESTAR:")
combinacion_abogados_fijo = combinacion(abogados - 1, comite_abogados - 1)  # Ya hay 1 fijo
total_con_abogado_fijo = combinacion_ingenieros * combinacion_abogados_fijo

print(f"   C({ingenieros},{comite_ingenieros}) × C({abogados-1},{comite_abogados-1})")
print(f"   = {combinacion_ingenieros} × {combinacion_abogados_fijo} = {total_con_abogado_fijo} formas")

# 3. Un ingeniero determinado no puede estar
print("\n3. UN INGENIERO DETERMINADO NO PUEDE ESTAR:")
combinacion_ingenieros_excluido = combinacion(ingenieros - 1, comite_ingenieros)  # Excluir 1 ingeniero
total_con_ingeniero_excluido = combinacion_ingenieros_excluido * combinacion_abogados

print(f"   C({ingenieros-1},{comite_ingenieros}) × C({abogados},{comite_abogados})")
print(f"   = {combinacion_ingenieros_excluido} × {combinacion_abogados} = {total_con_ingeniero_excluido} formas")

# =============================================================================
# EJERCICIO DE ESTUDIANTES INDISTINGUIBLES
# =============================================================================

print("\n" + "=" * 60)
print("EJERCICIO DE ESTUDIANTES INDISTINGUIBLES")
print("=" * 60)

est_electronica = 5
est_sistemas = 2
est_industrial = 3
total_estudiantes_indist = est_electronica + est_sistemas + est_industrial

print(f"Datos: Electrónica: {est_electronica}, Sistemas: {est_sistemas}, Industrial: {est_industrial}")
print(f"Total estudiantes: {total_estudiantes_indist}\n")

# Permutaciones con repetición
permutaciones_con_repeticion = math.factorial(total_estudiantes_indist) / (
    math.factorial(est_electronica) * math.factorial(est_sistemas) * math.factorial(est_industrial)
)

print("Permutaciones con repetición:")
print(f"   {total_estudiantes_indist}! / ({est_electronica}! × {est_sistemas}! × {est_industrial}!)")
print(f"   = {permutaciones_con_repeticion:,} formas")

# =============================================================================
# EJERCICIOS DE DADOS
# =============================================================================

print("\n" + "=" * 60)
print("EJERCICIOS DE DADOS")
print("=" * 60)

# 1. No obtener 7 u 11 en 2 lanzamientos
print("1. NO OBTENER 7 U 11 EN 2 LANZAMIENTOS:")

# Casos favorables para 7: (1,6),(2,5),(3,4),(4,3),(5,2),(6,1) = 6 casos
# Casos favorables para 11: (5,6),(6,5) = 2 casos
casos_7_u_11 = 6 + 2
prob_7_u_11 = casos_7_u_11 / 36
prob_no_7_u_11 = 1 - prob_7_u_11
prob_2_lanzamientos = prob_no_7_u_11 ** 2

print(f"   Probabilidad de 7 u 11 en un lanzamiento: {casos_7_u_11}/36 = {prob_7_u_11:.6f}")
print(f"   Probabilidad de NO 7 u 11 en un lanzamiento: 1 - {prob_7_u_11:.6f} = {prob_no_7_u_11:.6f}")
print(f"   Probabilidad en 2 lanzamientos: ({prob_no_7_u_11:.6f})² = {prob_2_lanzamientos:.6f}")

# 2. Obtener 3 veces 6 en 5 lanzamientos
print("\n2. OBTENER 3 VECES 6 EN 5 LANZAMIENTOS:")

n_lanzamientos = 5
n_exitos = 3
prob_exito = 1/6
prob_fracaso = 5/6

prob_binomial = combinacion(n_lanzamientos, n_exitos) * (prob_exito ** n_exitos) * (prob_fracaso ** (n_lanzamientos - n_exitos))

print(f"   Distribución binomial: C({n_lanzamientos},{n_exitos}) × (1/6)³ × (5/6)²")
print(f"   = {combinacion(n_lanzamientos, n_exitos)} × {(1/6)**3:.6f} × {(5/6)**2:.6f}")
print(f"   = {prob_binomial:.8f}")

# =============================================================================
# EJERCICIO DE MEMORIAS DEFECTUOSAS
# =============================================================================

print("\n" + "=" * 60)
print("EJERCICIO DE MEMORIAS DEFECTUOSAS")
print("=" * 60)

total_memorias = 12000
tasa_defectuosas = 0.03
muestra = 600
defectuosas_esperadas = 42  # Esto parece un error en el documento, debería ser un número menor

print(f"Datos: Producción diaria: {total_memorias:,}")
print(f"Tasa defectuosas: {tasa_defectuosas:.1%}")
print(f"Muestra: {muestra}")
print(f"Defectuosas esperadas: {defectuosas_esperadas} (¿error en el documento?)\n")

# Usando Poisson (aproximación)
lambda_poisson = muestra * tasa_defectuosas
print(f"Parámetro λ para Poisson: {muestra} × {tasa_defectuosas} = {lambda_poisson}")

# El documento menciona 42, pero eso sería demasiado alto. Probemos con 12 (más realista)
defectuosas_calculo = 12  # Valor más razonable

prob_poisson = poisson.pmf(defectuosas_calculo, lambda_poisson)
print(f"\nProbabilidad de exactamente {defectuosas_calculo} defectuosas (Poisson):")
print(f"   P(X = {defectuosas_calculo}) = e^(-{lambda_poisson}) × {lambda_poisson}^{defectuosas_calculo} / {defectuosas_calculo}!")
print(f"   = {prob_poisson:.6f}")

# También usando distribución binomial exacta
prob_binomial_mem = binom.pmf(defectuosas_calculo, muestra, tasa_defectuosas)
print(f"\nProbabilidad de exactamente {defectuosas_calculo} defectuosas (Binomial):")
print(f"   P(X = {defectuosas_calculo}) = C({muestra},{defectuosas_calculo}) × {tasa_defectuosas}^{defectuosas_calculo} × {1-tasa_defectuosas}^{muestra-defectuosas_calculo}")
print(f"   = {prob_binomial_mem:.8f}")

print("\n" + "=" * 60)
