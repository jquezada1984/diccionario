
diccionario = {
    "abismo": "Lugar muy profundo o peligroso; también una situación extrema.",
    "abolir": "Eliminar una ley, costumbre o práctica.",
    "abrazar": "Rodear con los brazos para mostrar cariño.",
    "abundar": "Existir en gran cantidad.",
    "accidente": "Suceso imprevisto que causa daño o perjuicio.",
    "aceptar": "Recibir voluntariamente algo ofrecido.",
    "admirar": "Sentir respeto o aprecio por algo o alguien.",
    "afectar": "Causar efecto o influencia en algo o alguien.",
    "agradecer": "Mostrar gratitud por algo recibido.",
    "alegría": "Sentimiento de gozo o satisfacción.",
    "amar": "Sentir afecto profundo hacia alguien o algo.",
    "amistad": "Relación de afecto y confianza entre personas.",
    "andar": "Moverse de un lugar a otro caminando.",
    "aprender": "Adquirir conocimiento o habilidad.",
    "ayuda": "Acción de auxiliar o colaborar.",
    "belleza": "Cualidad que produce placer o admiración.",
    "bondad": "Cualidad de ser bueno o generoso.",
    "buscar": "Intentar encontrar algo.",
    "cambiar": "Sustituir una cosa por otra o modificarla.",
    "caminar": "Moverse andando con los pies.",
    "calma": "Estado de tranquilidad o quietud.",
    "comprender": "Entender el significado o razón de algo.",
    "confianza": "Esperanza firme en alguien o algo.",
    "corazón": "Órgano vital; también símbolo de los sentimientos.",
    "crecer": "Aumentar de tamaño, cantidad o madurez.",
    "crear": "Producir algo nuevo a partir de la imaginación o el trabajo.",
    "decidir": "Tomar una resolución después de considerar algo.",
    "descansar": "Recuperar fuerzas mediante la inactividad o el sueño.",
    "desear": "Tener ganas o aspiración de conseguir algo.",
    "energía": "Capacidad para realizar un trabajo o actividad.",
    "esperanza": "Confianza en que ocurrirá algo positivo.",
    "estudiar": "Aplicar la mente para aprender o comprender.",
    "felicidad": "Estado de satisfacción o alegría profunda.",
    "fuerza": "Capacidad para vencer resistencia o soportar peso.",
    "generosidad": "Tendencia a dar o compartir sin esperar nada a cambio.",
    "gracia": "Cualidad de ser agradable o divertido.",
    "hablar": "Comunicar ideas o sentimientos mediante palabras.",
    "honestidad": "Cualidad de actuar con verdad y rectitud.",
    "ilusión": "Esperanza o deseo que mueve a una persona.",
    "inteligencia": "Capacidad de comprender y resolver problemas.",
    "justicia": "Virtud de dar a cada uno lo que merece.",
    "libertad": "Estado de quien no está sometido a la voluntad de otro.",
    "luz": "Forma de energía que hace visibles los objetos.",
    "memoria": "Facultad de recordar hechos pasados.",
    "naturaleza": "Conjunto de seres y elementos del mundo físico.",
    "necesidad": "Falta de algo que se considera imprescindible.",
    "nobleza": "Cualidad moral de quien actúa con rectitud y generosidad.",
    "paciencia": "Capacidad de soportar con calma dificultades o demoras.",
    "paz": "Situación de tranquilidad y ausencia de conflicto.",
    "perdón": "Acción de liberar a alguien de una ofensa.",
    "respeto": "Consideración y valoración hacia los demás."
}

# Puedes añadir miles más aquí manualmente o generarlas con un script auxiliar.

print("📘 Diccionario interactivo en Python (escribe SALIR para terminar)\n")

while True:
    palabra = input("Escribe una palabra: ").lower()

    if palabra == "salir":
        print("👋 ¡Hasta luego!")
        break

    if palabra in diccionario:
        print(palabra + ": " + diccionario[palabra])
    else:
        print("❌ Esa palabra no está en el diccionario.")
