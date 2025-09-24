def quiz_independencia():
    """Quiz sobre la Independencia de las 13 colonias"""

    # Preguntas y respuestas
    preguntas = [
        {
            "pregunta": "¿En qué año se firmó la Declaración de Independencia?",
            "opciones": ["A) 1776", "B) 1789", "C) 1804", "D) 1750"],
            "respuesta_correcta": "A"
        },
        {
            "pregunta": "¿Quién fue el principal autor de la Declaración de Independencia?",
            "opciones": ["A) George Washington", "B) Benjamin Franklin", "C) Thomas Jefferson", "D) John Adams"],
            "respuesta_correcta": "C"
        },
        {
            "pregunta": "¿Qué país apoyó a las colonias en su lucha contra Gran Bretaña?",
            "opciones": ["A) España", "B) Francia", "C) Portugal", "D) Holanda"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Cuál fue la primera batalla importante de la guerra?",
            "opciones": ["A) Yorktown", "B) Lexington y Concord", "C) Saratoga", "D) Bunker Hill"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Qué tratado puso fin oficialmente a la guerra de Independencia?",
            "opciones": ["A) Versalles", "B) Gante", "C) Utrecht", "D)  París (1783)"],
            "respuesta_correcta": "D"
        },
        {
            "pregunta": "¿Quién fue el comandante del ejército continental?",
            "opciones": ["A) John Adams", "B) George Washington", "C) Thomas Jefferson", "D) Alexander Hamilton"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Qué colonia fue la primera en declarar su independencia?",
            "opciones": ["A) Virginia", "B) Massachusetts", "C) Rhode Island", "D) Pennsylvania"],
            "respuesta_correcta": "C"
        },
        {
            "pregunta": "¿Cómo se llamaba el grupo que organizó el motín del té en Boston?",
            "opciones": ["A) Hijos de la Libertad", "B) Confederación de Colonias", "C) Patriotas Unidos", "D) Asamblea de Filadelfia"],
            "respuesta_correcta": "A"
        },
        {
            "pregunta": "¿Cuál fue el impuesto que más descontento causó en las colonias?",
            "opciones": ["A) Ley del Timbre", "B) Ley de Navegación", "C) Ley de Azúcar", "D) Ley de Acuartelamiento"],
            "respuesta_correcta": "A"
        },
        {
            "pregunta": "¿En qué ciudad se firmó la Declaración de Independencia?",
            "opciones": ["A) Nueva York", "B) Filadelfia", "C) Boston", "D) Washington"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Quién fue el rey de Inglaterra durante la independencia?",
            "opciones": ["A) Jorge II", "B) Jorge III", "C) Enrique VIII", "D) Carlos II"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Qué batalla marcó el final de la guerra en 1781?",
            "opciones": ["A) Saratoga", "B) Bunker Hill", "C) Yorktown", "D) Lexington"],
            "respuesta_correcta": "C"
        },
        {
            "pregunta": "¿Cuántas colonias declararon su independencia en 1776?",
            "opciones": ["A) 10", "B) 13", "C) 15", "D) 20"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Qué documento fue aprobado el 4 de julio de 1776?",
            "opciones": ["A) Constitución", "B) Declaración de Independencia", "C) Carta de Derechos", "D) Confederación"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Qué batalla se considera un punto de inflexión porque atrajo a Francia a la guerra?",
            "opciones": ["A) Yorktown", "B) Saratoga", "C) Bunker Hill", "D) Trenton"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Qué general británico se rindió en Yorktown?",
            "opciones": ["A) Cornwallis", "B) Howe", "C) Clinton", "D) Burgoyne"],
            "respuesta_correcta": "A"
        },
        {
            "pregunta": "¿Cuál fue la principal causa de la independencia?",
            "opciones": ["A) La esclavitud", "B) Los altos impuestos y falta de representación", "C) Las guerras con Francia", "D) La religión"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Qué famoso panfleto escribió Thomas Paine para motivar la independencia?",
            "opciones": ["A) El Federalista", "B) Sentido Común", "C) Los Derechos del Hombre", "D) Carta a las Colonias"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Cómo se llamó el congreso donde se aprobó la independencia?",
            "opciones": ["A) Congreso de Boston", "B) Segundo Congreso Continental", "C) Asamblea de Filadelfia", "D) Convención de Nueva York"],
            "respuesta_correcta": "B"
        },
        {
            "pregunta": "¿Qué colonia fue la última en ratificar la Constitución después de la independencia?",
            "opciones": ["A) Virginia", "B) Rhode Island", "C) Georgia", "D) Delaware"],
            "respuesta_correcta": "B"
        }
    ]

    puntuacion = 0
    total_preguntas = len(preguntas)

    print("\n" + "="*50)
    print("   QUIZ: INDEPENDENCIA DE LAS 13 COLONIAS")
    print("="*50)
    print(f"Responde las siguientes {total_preguntas} preguntas:\n")

    # Iterar por cada pregunta
    for i, pregunta_data in enumerate(preguntas, 1):
        print(f"Pregunta {i}: {pregunta_data['pregunta']}")
        
        for opcion in pregunta_data['opciones']:
            print(f"  {opcion}")
        
        # Obtener respuesta del usuario
        while True:
            respuesta = input("\nTu respuesta (A, B, C, D): ").upper().strip()
            if respuesta in ['A', 'B', 'C', 'D']:
                break
            else:
                print("Por favor, ingresa una opción válida (A, B, C, D)")
        
        # Verificar respuesta
        if respuesta == pregunta_data['respuesta_correcta']:
            print("✔️ ¡Correcto!\n")
            puntuacion += 1
        else:
            print(f"❌ Incorrecto. La respuesta correcta era: {pregunta_data['respuesta_correcta']}\n")
        
        print("-"*40)

    # Mostrar resultados finales
    porcentaje = (puntuacion / total_preguntas) * 100
    print("\n" + "="*50)
    print("          RESULTADOS FINALES")
    print("="*50)
    print(f"Respuestas correctas: {puntuacion}/{total_preguntas}")
    print(f"Porcentaje: {porcentaje:.1f}%")

    # Mensaje según rendimiento
    if porcentaje >= 80:
        print("🎉 ¡Excelente! Sabes mucho sobre la Independencia de EE.UU.")
    elif porcentaje >= 60:
        print("👍 ¡Bien! Tienes buenos conocimientos.")
    elif porcentaje >= 40:
        print("🤔 Regular. Te recomiendo repasar un poco más.")
    else:
        print("📚 Necesitas repasar los temas de la Independencia de las 13 colonias.")

# Función para ejecutar el quiz
def main():
    """Función principal para ejecutar el quiz"""
    try:
        quiz_independencia()
        
        # Preguntar si quiere repetir
        print("\n¿Quieres intentar de nuevo? (s/n): ", end="")
        repetir = input().lower().strip()
        if repetir == 's' or repetir == 'si':
            main()
        else:
            print("\n¡Gracias por jugar! 👋")

    except KeyboardInterrupt:
        print("\n\nQuiz interrumpido. ¡Hasta luego! 👋")
    except Exception as e:
        print(f"\n❌ Ocurrió un error: {e}")

# Ejecutar el quiz
if __name__ == "__main__":
    main()