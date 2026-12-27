"""
Quién es el usuario de cada pestaña abierta.

Lo anota precarga, después de que Firebase confirma el token de su sesión. Todo lo demás (generar, cobrar, mostrar
créditos) lo pregunta aquí. Nunca se toma de un dato que mande el navegador, porque ahí cualquiera puede cambiarlo.
"""
import threading
import time
from collections import OrderedDict

VIDA = 24 * 60 * 60 #Segundos sin uso para olvidar una pestaña.
MAXIMO = 5000 #Pestañas que se recuerdan a la vez.

_pestanas = OrderedDict() #session_hash: (documento_id, último uso), de la menos a la más reciente.
_candado = threading.Lock()

def abre(request, documento_id):
    """Anota de quién es la pestaña. Solo se llama con un usuario ya comprobado."""
    if not request.session_hash:
        return
    with _candado:
        _pestanas[request.session_hash] = (documento_id, time.time())
        _pestanas.move_to_end(request.session_hash)
        while len(_pestanas) > MAXIMO:
            _pestanas.popitem(last=False)

def cierra(request):
    """Olvida de quién es la pestaña."""
    with _candado:
        _pestanas.pop(request.session_hash, None)

def usuario(request):
    """Regresa el ID del documento del usuario de la pestaña, o None si no ha comprobado su sesión."""
    with _candado:
        documento_id, ultimo_uso = _pestanas.get(request.session_hash, (None, 0))
        if time.time() - ultimo_uso > VIDA:
            _pestanas.pop(request.session_hash, None)
            return None
        _pestanas[request.session_hash] = (documento_id, time.time())
        _pestanas.move_to_end(request.session_hash)
        return documento_id
