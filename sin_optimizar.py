"""
SISTEMA DE PLANIFICACIÓN DE HORARIOS ACADÉMICOS - VERSIÓN INEFICIENTE
====================================================================

Esta versión implementa deliberadamente malas prácticas de diseño para demostrar
la importancia de la optimización algorítmica.

Características ineficientes intencionalmente:
- Algoritmo de fuerza bruta O(n³)
- Verificación recursiva innecesaria
- Reordenamiento constante de listas
- Búsqueda lineal en todas las operaciones
- Estructuras de datos simples (listas)
- Conversiones repetitivas de formato
- Sin índices para búsquedas
"""

import time
import random
from typing import List, Dict, Tuple, Optional
from datetime import datetime, timedelta
import sys


class PlanificadorHorariosIneficiente:
    """
    Implementación ineficiente del planificador de horarios académicos.
    Utiliza algoritmos de fuerza bruta y estructuras de datos simples.
    """
    
    def __init__(self):
        # Estructuras de datos simples (ineficientes)
        self.clases = []  # Lista simple sin índices
        self.aulas = []   # Lista simple sin índices
        self.profesores = []  # Lista simple sin índices
        self.horarios = []    # Lista simple sin índices
        self.conflictos = []  # Lista para almacenar conflictos
        
    def agregar_clase(self, nombre: str, duracion: int, profesor: str, estudiantes: int) -> bool:
        """
        Agrega una clase a la lista. Ineficiente: búsqueda lineal O(n).
        """
        # Verificación ineficiente: búsqueda lineal en toda la lista
        for clase in self.clases:
            if clase['nombre'] == nombre:
                return False
        
        # Conversión repetitiva de formato (ineficiente)
        clase_nueva = {
            'nombre': nombre,
            'duracion': duracion,
            'profesor': profesor,
            'estudiantes': estudiantes,
            'aula_asignada': None,
            'horario_asignado': None
        }
        
        # Inserción al final de la lista (ineficiente para búsquedas posteriores)
        self.clases.append(clase_nueva)
        
        # Reordenamiento innecesario de toda la lista
        self._reordenar_clases()
        return True
    
    def registrar_aula(self, nombre: str, capacidad: int) -> bool:
        """
        Registra un aula. Ineficiente: búsqueda lineal O(n).
        """
        # Búsqueda lineal ineficiente
        for aula in self.aulas:
            if aula['nombre'] == nombre:
                return False
        
        aula_nueva = {
            'nombre': nombre,
            'capacidad': capacidad,
            'horarios_ocupados': []
        }
        
        self.aulas.append(aula_nueva)
        
        # Reordenamiento innecesario
        self._reordenar_aulas()
        return True
    
    def gestionar_profesor(self, nombre: str, disponibilidad: List[str]) -> bool:
        """
        Gestiona un profesor. Ineficiente: búsqueda lineal O(n).
        """
        # Búsqueda lineal ineficiente
        for profesor in self.profesores:
            if profesor['nombre'] == nombre:
                return False
        
        profesor_nuevo = {
            'nombre': nombre,
            'disponibilidad': disponibilidad,
            'clases_asignadas': []
        }
        
        self.profesores.append(profesor_nuevo)
        
        # Reordenamiento innecesario
        self._reordenar_profesores()
        return True
    
    def generar_horarios_fuerza_bruta(self) -> Dict:
        """
        Algoritmo de fuerza bruta O(n³) para generar horarios.
        Intencionalmente ineficiente.
        """
        inicio = time.time()
        asignaciones_exitosas = 0
        conflictos_encontrados = 0
        
        # Algoritmo de fuerza bruta: triple bucle anidado O(n³)
        for clase in self.clases:
            if clase['aula_asignada'] is not None:
                continue
                
            for aula in self.aulas:
                if aula['capacidad'] < clase['estudiantes']:
                    continue
                
                for horario in self._generar_franjas_horarias():
                    # Verificación recursiva innecesaria
                    if self._verificar_conflicto_recursivo(clase, aula, horario):
                        conflictos_encontrados += 1
                        continue
                    
                    # Asignación exitosa
                    clase['aula_asignada'] = aula['nombre']
                    clase['horario_asignado'] = horario
                    aula['horarios_ocupados'].append(horario)
                    
                    # Búsqueda lineal para actualizar profesor
                    for profesor in self.profesores:
                        if profesor['nombre'] == clase['profesor']:
                            profesor['clases_asignadas'].append({
                                'clase': clase['nombre'],
                                'horario': horario
                            })
                            break
                    
                    asignaciones_exitosas += 1
                    break
        
        tiempo_ejecucion = time.time() - inicio
        
        return {
            'asignaciones_exitosas': asignaciones_exitosas,
            'conflictos_encontrados': conflictos_encontrados,
            'tiempo_ejecucion': tiempo_ejecucion,
            'total_clases': len(self.clases)
        }
    
    def _verificar_conflicto_recursivo(self, clase: Dict, aula: Dict, horario: str) -> bool:
        """
        Verificación recursiva innecesaria de conflictos.
        Intencionalmente ineficiente.
        """
        # Conversión repetitiva de formato (ineficiente)
        horario_inicio = self._convertir_horario_a_minutos(horario)
        horario_fin = horario_inicio + clase['duracion']
        
        # Verificación recursiva innecesaria
        return self._verificar_solapamiento_recursivo(aula['horarios_ocupados'], horario_inicio, horario_fin, 0)
    
    def _verificar_solapamiento_recursivo(self, horarios_ocupados: List, inicio: int, fin: int, indice: int) -> bool:
        """
        Verificación recursiva innecesaria de solapamientos.
        """
        if indice >= len(horarios_ocupados):
            return False
        
        # Conversión repetitiva de formato
        horario_ocupado = self._convertir_horario_a_minutos(horarios_ocupados[indice])
        duracion_ocupada = 60  # Asumiendo 1 hora por defecto
        
        # Verificación de solapamiento
        if not (fin <= horario_ocupado or inicio >= horario_ocupado + duracion_ocupada):
            return True
        
        # Llamada recursiva innecesaria
        return self._verificar_solapamiento_recursivo(horarios_ocupados, inicio, fin, indice + 1)
    
    def buscar_horario_profesor(self, nombre_profesor: str) -> List[Dict]:
        """
        Búsqueda lineal O(n) para encontrar horarios de un profesor.
        Intencionalmente ineficiente.
        """
        horarios_profesor = []
        
        # Búsqueda lineal ineficiente
        for profesor in self.profesores:
            if profesor['nombre'] == nombre_profesor:
                # Búsqueda lineal adicional en clases asignadas
                for clase_asignada in profesor['clases_asignadas']:
                    # Búsqueda lineal para obtener detalles de la clase
                    for clase in self.clases:
                        if clase['nombre'] == clase_asignada['clase']:
                            horarios_profesor.append({
                                'clase': clase['nombre'],
                                'horario': clase_asignada['horario'],
                                'aula': clase['aula_asignada'],
                                'estudiantes': clase['estudiantes']
                            })
                            break
                break
        
        return horarios_profesor
    
    def obtener_estadisticas_utilizacion(self) -> Dict:
        """
        Calcula estadísticas de utilización. Ineficiente: múltiples búsquedas lineales.
        """
        total_aulas = len(self.aulas)
        aulas_utilizadas = 0
        total_capacidad = 0
        capacidad_utilizada = 0
        
        # Múltiples búsquedas lineales ineficientes
        for aula in self.aulas:
            total_capacidad += aula['capacidad']
            if aula['horarios_ocupados']:
                aulas_utilizadas += 1
                # Búsqueda lineal para contar estudiantes
                for clase in self.clases:
                    if clase['aula_asignada'] == aula['nombre']:
                        capacidad_utilizada += clase['estudiantes']
        
        utilizacion_porcentaje = (capacidad_utilizada / total_capacidad * 100) if total_capacidad > 0 else 0
        
        return {
            'total_aulas': total_aulas,
            'aulas_utilizadas': aulas_utilizadas,
            'utilizacion_porcentaje': utilizacion_porcentaje,
            'total_capacidad': total_capacidad,
            'capacidad_utilizada': capacidad_utilizada
        }
    
    def validar_restricciones(self) -> List[str]:
        """
        Validación de restricciones. Ineficiente: múltiples búsquedas lineales.
        """
        violaciones = []
        
        # Validación ineficiente: múltiples búsquedas lineales
        for clase in self.clases:
            if clase['aula_asignada'] is None:
                continue
            
            # Búsqueda lineal para encontrar aula
            aula = None
            for a in self.aulas:
                if a['nombre'] == clase['aula_asignada']:
                    aula = a
                    break
            
            if aula and clase['estudiantes'] > aula['capacidad']:
                violaciones.append(f"Clase {clase['nombre']} excede capacidad del aula {aula['nombre']}")
            
            # Búsqueda lineal para verificar disponibilidad del profesor
            profesor = None
            for p in self.profesores:
                if p['nombre'] == clase['profesor']:
                    profesor = p
                    break
            
            if profesor and clase['horario_asignado']:
                if clase['horario_asignado'] not in profesor['disponibilidad']:
                    violaciones.append(f"Profesor {profesor['nombre']} no disponible en {clase['horario_asignado']}")
        
        return violaciones
    
    def _reordenar_clases(self):
        """
        Reordenamiento innecesario de la lista de clases.
        """
        # Ordenamiento por nombre (ineficiente para búsquedas frecuentes)
        self.clases.sort(key=lambda x: x['nombre'])
    
    def _reordenar_aulas(self):
        """
        Reordenamiento innecesario de la lista de aulas.
        """
        # Ordenamiento por nombre (ineficiente)
        self.aulas.sort(key=lambda x: x['nombre'])
    
    def _reordenar_profesores(self):
        """
        Reordenamiento innecesario de la lista de profesores.
        """
        # Ordenamiento por nombre (ineficiente)
        self.profesores.sort(key=lambda x: x['nombre'])
    
    def _generar_franjas_horarias(self) -> List[str]:
        """
        Genera franjas horarias. Ineficiente: conversiones repetitivas.
        """
        franjas = []
        # Conversión repetitiva de formato (ineficiente)
        for hora in range(8, 18):  # 8 AM a 6 PM
            for minuto in [0, 30]:  # Cada 30 minutos
                franjas.append(f"{hora:02d}:{minuto:02d}")
        return franjas
    
    def _convertir_horario_a_minutos(self, horario: str) -> int:
        """
        Conversión repetitiva de formato de horario.
        Ineficiente: se llama múltiples veces para el mismo horario.
        """
        # Conversión repetitiva innecesaria
        partes = horario.split(':')
        return int(partes[0]) * 60 + int(partes[1])
    
    def limpiar_datos(self):
        """
        Limpia todos los datos del planificador.
        """
        self.clases.clear()
        self.aulas.clear()
        self.profesores.clear()
        self.horarios.clear()
        self.conflictos.clear()


def ejecutar_pruebas_estres():
    """
    Ejecuta pruebas de estrés para la versión ineficiente.
    """
    print("=" * 60)
    print("PRUEBAS DE ESTRÉS - VERSIÓN INEFICIENTE")
    print("=" * 60)
    
    planificador = PlanificadorHorariosIneficiente()
    
    # Configuración de prueba
    tamanos_prueba = [10, 25, 50, 100, 200]
    
    for tamano in tamanos_prueba:
        print(f"\n--- Prueba con {tamano} clases ---")
        
        # Limpiar datos
        planificador.limpiar_datos()
        
        # Configurar aulas
        for i in range(tamano // 5 + 1):
            planificador.registrar_aula(f"Aula_{i+1}", random.randint(20, 50))
        
        # Configurar profesores
        for i in range(tamano // 3 + 1):
            disponibilidad = [f"{h:02d}:00" for h in range(8, 18)]
            planificador.gestionar_profesor(f"Prof_{i+1}", disponibilidad)
        
        # Agregar clases
        inicio_agregar = time.time()
        for i in range(tamano):
            nombre = f"Clase_{i+1}"
            duracion = random.choice([60, 90, 120])
            profesor = f"Prof_{random.randint(1, tamano // 3 + 1)}"
            estudiantes = random.randint(15, 40)
            planificador.agregar_clase(nombre, duracion, profesor, estudiantes)
        tiempo_agregar = time.time() - inicio_agregar
        
        # Generar horarios
        resultado = planificador.generar_horarios_fuerza_bruta()
        
        # Estadísticas
        stats = planificador.obtener_estadisticas_utilizacion()
        
        print(f"Tiempo agregar clases: {tiempo_agregar:.4f}s")
        print(f"Tiempo generar horarios: {resultado['tiempo_ejecucion']:.4f}s")
        print(f"Asignaciones exitosas: {resultado['asignaciones_exitosas']}/{resultado['total_clases']}")
        print(f"Utilización aulas: {stats['utilizacion_porcentaje']:.1f}%")
        print(f"Conflictos encontrados: {resultado['conflictos_encontrados']}")
        
        # Verificar límites de escalabilidad
        if resultado['tiempo_ejecucion'] > 10:  # Más de 10 segundos
            print(f"⚠️  LÍMITE DE ESCALABILIDAD ALCANZADO en {tamano} clases")
            break


if __name__ == "__main__":
    print("Sistema de Planificación de Horarios Académicos - Versión Ineficiente")
    print("Características: Algoritmos O(n³), búsquedas lineales, estructuras simples")
    print()
    
    # Ejecutar pruebas de estrés
    ejecutar_pruebas_estres()
    
    print("\n" + "=" * 60)
    print("ANÁLISIS DE COMPLEJIDAD - VERSIÓN INEFICIENTE")
    print("=" * 60)
    print("• Agregar clase: O(n) - búsqueda lineal")
    print("• Generar horarios: O(n³) - triple bucle anidado")
    print("• Buscar horario profesor: O(n) - búsqueda lineal")
    print("• Verificar conflictos: O(n) - recursión innecesaria")
    print("• Estadísticas: O(n²) - múltiples búsquedas lineales")
    print("• Memoria: O(n) - listas simples sin optimización")
