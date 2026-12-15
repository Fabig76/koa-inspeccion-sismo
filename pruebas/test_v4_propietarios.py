#!/usr/bin/env python3
"""Pruebas de la entrada de propietarios (API). Requiere el servidor de pruebas ya corriendo y haber ejecutado antes
test_v3_servidor.py (crea los usuarios ing1, tec1 y cons1).  Uso: python3 pruebas/test_v4_propietarios.py [http://127.0.0.1:8123]"""
import json, sys, urllib.request
B = sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:8123'
ok = bad = 0
def T(n, c):
    global ok, bad
    if c: ok += 1
    else: bad += 1; print('FALLA:', n)
def call(m, p, tok=None, data=None, raw=None):
    h = {}
    if tok: h['Authorization'] = 'Bearer ' + tok
    body = raw
    if data is not None: h['Content-Type'] = 'application/json'; body = json.dumps(data).encode()
    r = urllib.request.Request(B + p, data=body, method=m, headers=h)
    try:
        x = urllib.request.urlopen(r); b = x.read()
        try: return x.status, json.loads(b or b'{}')
        except Exception: return x.status, b
    except urllib.error.HTTPError as e:
        try: return e.code, json.loads(e.read() or b'{}')
        except Exception: return e.code, {}
JPG = bytes([0xFF, 0xD8, 0xFF, 0xE0]) + b'0' * 400 + bytes([0xFF, 0xD9])
adm = call('POST', '/api/login', data={'user': 'admin1', 'pass': 'AdminPrueba123'})[1]['token']
ing = call('POST', '/api/login', data={'user': 'ing1', 'pass': 'InspPrueba123'})[1]['token']
tec = call('POST', '/api/login', data={'user': 'tec1', 'pass': 'InspPrueba123'})[1]['token']
con = call('POST', '/api/login', data={'user': 'cons1', 'pass': 'InspPrueba123'})[1]['token']
# lista de correos: solo el administrador
s, j = call('POST', '/api/propietarios/importar', adm, {'filas': [{'apto': '704', 'correos': ['Dueno704@Ejemplo.com'], 'nombre': 'PRUEBA UNO'}, {'apto': '705', 'correos': ['dueno705@ejemplo.com', 'otro705@ejemplo.com'], 'nombre': 'PRUEBA DOS'}, {'apto': '106', 'correos': ['x@ejemplo.com']}, {'apto': '1101', 'correos': ['malo']}]})
T('importa válidos y rechaza apto inexistente y correo malo', s == 200 and j['ok'] == 2 and len(j['errores']) == 2)
T('ingeniero no importa correos', call('POST', '/api/propietarios/importar', ing, {'filas': []})[0] == 403)
T('ingeniero no ve correos', call('GET', '/api/propietarios', ing)[0] == 403)
s, j = call('GET', '/api/propietarios', adm); T('admin ve la lista', s == 200 and j['aptos']['704']['correos'] == ['dueno704@ejemplo.com'])
# entrada del propietario
T('correo equivocado no entra', call('POST', '/api/prop/login', data={'apto': '704', 'correo': 'dueno705@ejemplo.com'})[0] == 401)
T('apto sin registro no entra', call('POST', '/api/prop/login', data={'apto': '801', 'correo': 'dueno704@ejemplo.com'})[0] == 401)
s, j = call('POST', '/api/prop/login', data={'apto': ' 704 ', 'correo': ' DUENO704@ejemplo.com '}); T('entra con apto y correo (sin importar mayúsculas)', s == 200 and j['apto'] == '704'); p4 = j['token']
p5 = call('POST', '/api/prop/login', data={'apto': '705', 'correo': 'otro705@ejemplo.com'})[1]['token']; T('segundo correo también entra', bool(p5))
# el propietario no ve nada del portal
for ruta in ['/api/state?since=0', '/api/me', '/api/aportes', '/api/propietarios', '/api/respaldo', '/api/photos/x', '/api/users']:
    T('propietario sin acceso a ' + ruta, call('GET', ruta, p4)[0] in (401, 403))
T('propietario no escribe registros', call('PUT', '/api/items/a704-pasillo', p4, {'status': 'sin_dano', 'fotos': []})[0] == 401)
T('sin sesión no hay aportes', call('GET', '/api/prop/mis')[0] == 401)
# envío de fotos
T('foto que no es JPEG se rechaza', call('PUT', '/api/prop/fotos/aaaaaaaa0001', p4, raw=b'hola' * 60)[0] == 400)
T('sube foto', call('PUT', '/api/prop/fotos/aaaaaaaa0001', p4, raw=JPG)[0] == 200)
base = {'foto': 'aaaaaaaa0001', 'muro': 'fachada', 'desc': 'Fisura junto a la ventana', 'nombre': 'Persona de prueba', 'tel': '3000000000', 'autoriza': True}
T('sin autorización no se registra', call('POST', '/api/prop/aportes', p4, dict(base, autoriza=False))[0] == 400)
T('muro distinto a pasillo o fachada no se acepta', call('POST', '/api/prop/aportes', p4, dict(base, muro='cocina'))[0] == 400)
T('sin descripción no se registra', call('POST', '/api/prop/aportes', p4, dict(base, desc=''))[0] == 400)
T('foto que no llegó no se registra', call('POST', '/api/prop/aportes', p4, dict(base, foto='zzzzzzzz9999'))[0] == 400)
s, j = call('POST', '/api/prop/aportes', p4, base); T('registra el aporte', s == 200 and j.get('id')); ap = j.get('id')
T('reenviar la misma foto no la duplica', call('POST', '/api/prop/aportes', p4, base)[1].get('existed') is True)
s, j = call('GET', '/api/prop/mis', p4); T('ve sus fotos', s == 200 and len(j['aportes']) == 1 and j['aportes'][0]['muro'] == 'fachada')
T('ve su propia foto', call('GET', '/api/prop/fotos/aaaaaaaa0001', p4)[0] == 200)
T('otro apartamento no ve esa foto', call('GET', '/api/prop/fotos/aaaaaaaa0001', p5)[0] == 404)
_id = j['aportes'][0]['id']
T('puede corregir la descripción de lo que ya envió', call('PUT', '/api/prop/aportes/' + _id, p4, {'desc': 'Descripción corregida por el propietario'})[0] == 200 and call('GET', '/api/prop/mis', p4)[1]['aportes'][0]['desc'].startswith('Descripción corregida'))
T('no acepta descripción vacía', call('PUT', '/api/prop/aportes/' + _id, p4, {'desc': ''})[0] == 400)
T('otro apartamento no puede editarla', call('PUT', '/api/prop/aportes/' + _id, p5, {'desc': 'intento ajeno de cambio'})[0] == 404)
T('al volver a entrar recibe su nombre para no repetirlo', bool((j.get('quien') or {}).get('nombre')))
T('otro apartamento no ve esos aportes', len(call('GET', '/api/prop/mis', p5)[1]['aportes']) == 0)
T('otro apartamento no recibe datos de contacto ajenos', call('GET', '/api/prop/mis', p5)[1].get('quien') is None)
T('otro apartamento no retira el aporte', call('DELETE', '/api/prop/aportes/' + ap, p5)[0] == 404)
# equipo
s, j = call('GET', '/api/aportes', ing); T('ingeniero ve los aportes sin dirección IP', s == 200 and len(j['items']) == 1 and 'ip' not in j['items'][0] and j['items'][0]['nombre'] == 'Persona de prueba')
T('ingeniero ve la foto', call('GET', '/api/aportes/foto/704/aaaaaaaa0001', ing)[0] == 200)
T('consulta no ve aportes', call('GET', '/api/aportes', con)[0] == 403)
T('técnico de fachada no ve aportes', call('GET', '/api/aportes', tec)[0] == 403)
s0, st0 = call('GET', '/api/state?since=0', ing)
T('los aportes no crean registros de inspección', 'a704-fachada' not in st0['items'] or not st0['items']['a704-fachada'].get('status'))
T('ingeniero marca vista', call('PUT', '/api/aportes/' + ap, ing, {'estado': 'visto'})[0] == 200)
T('el propietario la ve como vista', call('GET', '/api/prop/mis', p4)[1]['aportes'][0]['visto'] is True)
T('ya vista, el propietario no la retira', call('DELETE', '/api/prop/aportes/' + ap, p4)[0] == 409)
call('PUT', '/api/prop/fotos/aaaaaaaa0002', p4, raw=JPG); ap2 = call('POST', '/api/prop/aportes', p4, dict(base, foto='aaaaaaaa0002', muro='pasillo'))[1]['id']
T('retira una foto sin revisar', call('DELETE', '/api/prop/aportes/' + ap2, p4)[0] == 200)
T('la retirada ya no aparece al ingeniero', len(call('GET', '/api/aportes', ing)[1]['items']) == 1)
# máximo 3 fotos por muro
for k in (3, 4, 5):
    call('PUT', f'/api/prop/fotos/aaaaaaaa000{k}', p4, raw=JPG)
r = [call('POST', '/api/prop/aportes', p4, dict(base, foto=f'aaaaaaaa000{k}'))[0] for k in (3, 4, 5)]
T('máximo 3 fotos por muro', r == [200, 200, 409])
T('el otro muro sí recibe', call('POST', '/api/prop/aportes', p4, dict(base, foto='aaaaaaaa0005', muro='pasillo'))[0] == 200)
# cambio de correo por el administrador
T('admin corrige el correo', call('PUT', '/api/propietarios/704', adm, {'correos': 'nuevo704@ejemplo.com', 'nombre': 'PRUEBA UNO'})[0] == 200)
T('la sesión anterior deja de servir', call('GET', '/api/prop/mis', p4)[0] == 401)
T('el correo viejo ya no entra', call('POST', '/api/prop/login', data={'apto': '704', 'correo': 'dueno704@ejemplo.com'})[0] == 401)
p4 = call('POST', '/api/prop/login', data={'apto': '704', 'correo': 'nuevo704@ejemplo.com'})[1].get('token'); T('el correo nuevo entra y conserva sus fotos', bool(p4) and len(call('GET', '/api/prop/mis', p4)[1]['aportes']) == 4)
T('admin desactiva el acceso', call('PUT', '/api/propietarios/705', adm, {'activo': False})[0] == 200 and call('GET', '/api/prop/mis', p5)[0] == 401)
T('desactivado no entra', call('POST', '/api/prop/login', data={'apto': '705', 'correo': 'otro705@ejemplo.com'})[0] == 401)
# bloqueo por intentos
for _ in range(5): call('POST', '/api/prop/login', data={'apto': '903', 'correo': 'adivina@ejemplo.com'})
T('bloquea tras 5 intentos fallidos', call('POST', '/api/prop/login', data={'apto': '903', 'correo': 'adivina@ejemplo.com'})[0] == 429)
print(f'PROPIETARIOS: {ok} correctas, {bad} fallas'); sys.exit(1 if bad else 0)
