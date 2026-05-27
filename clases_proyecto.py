class Usuario:
    def __init__(self, id_usuario, username, password, rol, correo):
        self.id_usuario = id_usuario
        self.username = username
        self.password = password
        self.rol = rol
        self.correo = correo
        self.estado_cuenta = "Activo"
    
class Administrador(Usuario):
    def __init__(self, id_usuario, username, password, correo):
        super(). __init__(id_usuario, username, password, "Admin", correo)

class Alumno(Usuario):
    def __init__(self, id_usuario, username, password, correo, nombre_completo, carrera, semestre):
        super(). __init__(id_usuario, username, password, "Alumno", correo)
        
        self.nombre_completo = nombre_completo
        self.carrera = carrera
        self.semestre = semestre
              
class Profesor(Usuario):
    def __init__(self, id_usuario, username, password, correo, nombre_completo, especialidad):
        super(). __init__(id_usuario, username, password, "Docente", correo)
        self.nombre_completo = nombre_completo
        self.especialidad = especialidad
              
class Materia:
    def __init__(self, clave, nombre, creditos):
        self.clave = clave
        self.nombre = nombre
        self.creditos = creditos
              
class Calificacion:
    def __init__(self, valor_numerico, materia_nombre):
        self.valor_numerico = valor_numerico
        self.materia_nombre = materia_nombre