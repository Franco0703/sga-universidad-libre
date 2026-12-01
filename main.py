from modelos.estudiante import Estudiante
from modelos.docente import Docente

est = Estudiante("EST001", "Ana Ruiz", "ana@correo.com", "ING-SIS-01", "Ingeniería de Sistemas")
doc = Docente("DOC001", "Dr. Lopez", "lopez@correo.com", "POO", "Magíster")

for persona in (est, doc):
    print(persona.mostrar_info())

try:
    Docente("DOC002", "Maria", "maria@correo.com", "")
except ValueError as e:
    print("Error esperado:", e)