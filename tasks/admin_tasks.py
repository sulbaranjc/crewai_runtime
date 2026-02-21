from crewai import Task

def create_list_files_task(agent):
    return Task(
        description="Crea una carpeta llamada prueba, luego crea un archivo hola.txt con el contenido 'Hola mundo', y finalmente lista los archivos.",
        expected_output="Confirmación de creación y listado final.",
        agent=agent
    )