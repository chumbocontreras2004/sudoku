import sys
import os
import json
import random
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

import numpy as np


# ======================================================================
#  TU SOLVER (resuelvesudokuspye.py) - lógica sin cambios
# ======================================================================
def solsudokupye(A):
    posib = np.zeros((9, 9, 10))
    a1=0
    l1=0
    for i in range(9):
        for j in range(9):
            if A[i, j] == 0:
                k = 0  # <-- Movido fuera del bucle 'num'
                for num in range(1, 10):
                    if (
                        num in A[i, :]
                        or num in A[:, j]
                        or num
                        in A[
                            i // 3 * 3 : i // 3 * 3 + 3, j // 3 * 3 : j // 3 * 3 + 3
                        ]
                    ):
                        continue
                    else:
                        A[i, j] = num
                        posib[i, j, k] = num
                        k += 1
                if k == 1:
                    posib[i, j, :] = 0
                    continue
                else:
                    A[i, j] = 0
    def solver_anidado(A, posib):
        r=0
        for i in range(9):
                for j in range(9):
                    if A[i, j] == 0:
                        r+=1
                        s=0
                        for num in posib[i,j,:]:
                            if num != 0:
                                if (
                                num in A[i, :]
                                or num in A[:, j]
                                or num
                                in A[
                                    i // 3 * 3 : i // 3 * 3 + 3, j // 3 * 3 : j // 3 * 3 + 3
                                ]
                                ):
                                    continue
                                else:
                                    A[i, j] = num
                                    s+=1
                                    B = solver_anidado(A, posib)
                                    if B is not None:
                                        return B
                                    else:
                                        s=0
                                        A[i, j] = 0
                        if s==0:
                            return 
                        
        if r == 0:
            return A
    
        
    return solver_anidado(A, posib)


def resolver(grid):
    """Envuelve tu solver: recibe lista de 81 ints, devuelve lista de 81 o None."""
    A = np.array(grid, dtype=int).reshape(9, 9).copy()
    R = solsudokupye(A)
    return None if R is None else [int(x) for x in R.flatten()]


# ======================================================================
#  GENERADOR (rápido, con comprobación de solución única)
# ======================================================================
def _masks(g):
    f, c, b = [0] * 9, [0] * 9, [0] * 9
    for i, v in enumerate(g):
        if v:
            m = 1 << v
            f[i // 9] |= m
            c[i % 9] |= m
            b[i // 27 * 3 + i % 9 // 3] |= m
    return f, c, b


def _mejor(g, f, c, b):
    mejor, libres_m, n_m = -1, 0, 10
    for i in range(81):
        if g[i] == 0:
            libres = 0x3FE & ~(f[i // 9] | c[i % 9] | b[i // 27 * 3 + i % 9 // 3])
            k = bin(libres).count("1")
            if k < n_m:
                mejor, libres_m, n_m = i, libres, k
                if k == 0:
                    break
    return mejor, libres_m, n_m


def contar_soluciones(grid, limite=2):
    g = list(grid)
    f, c, b = _masks(g)
    n = 0

    def rec():
        nonlocal n
        i, libres, k = _mejor(g, f, c, b)
        if i < 0:
            n += 1
            return
        if k == 0:
            return
        r, cc, bb = i // 9, i % 9, i // 27 * 3 + i % 9 // 3
        for v in range(1, 10):
            if libres >> v & 1:
                m = 1 << v
                g[i] = v; f[r] |= m; c[cc] |= m; b[bb] |= m
                rec()
                g[i] = 0; f[r] &= ~m; c[cc] &= ~m; b[bb] &= ~m
                if n >= limite:
                    return

    rec()
    return n


def grid_completo():
    g = [0] * 81
    f, c, b = _masks(g)

    def rec():
        i, libres, k = _mejor(g, f, c, b)
        if i < 0:
            return True
        if k == 0:
            return False
        r, cc, bb = i // 9, i % 9, i // 27 * 3 + i % 9 // 3
        vals = [v for v in range(1, 10) if libres >> v & 1]
        random.shuffle(vals)
        for v in vals:
            m = 1 << v
            g[i] = v; f[r] |= m; c[cc] |= m; b[bb] |= m
            if rec():
                return True
            g[i] = 0; f[r] &= ~m; c[cc] &= ~m; b[bb] &= ~m
        return False

    rec()
    return g


# pistas que se dejan según dificultad (rango)
PISTAS = {"facil": (40, 45), "medio": (32, 36), "dificil": (24, 28)}


def crear_puzzle(dificultad):
    sol = grid_completo()
    p = sol[:]
    objetivo = random.randint(*PISTAS.get(dificultad, PISTAS["medio"]))
    pistas = 81
    orden = list(range(41))
    random.shuffle(orden)
    for i in orden:  # se quitan casillas por parejas simétricas
        if pistas <= objetivo:
            break
        j = 80 - i
        a, bb = p[i], p[j]
        p[i] = 0
        p[j] = 0
        if contar_soluciones(p) == 1:
            pistas -= 1 if i == j else 2
        else:
            p[i], p[j] = a, bb
    return p


# ======================================================================
#  SERVIDOR LOCAL
# ======================================================================
ESTADO = {"puzzle": None, "sol": None}
LOCK = threading.Lock()
ULTIMO_PING = {"t": time.time(), "visto": False}


def ruta(nombre):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, nombre)


def nueva_partida(d):
    for _ in range(5):
        p = crear_puzzle(d)
        sol = resolver(p)  # la solución sale de TU código
        if sol is not None:
            break
    with LOCK:
        ESTADO["puzzle"], ESTADO["sol"] = p, sol
    return p


def erroneas(grid):
    sol = ESTADO["sol"]
    return [i for i in range(81) if grid[i] and grid[i] != sol[i]]


def pista(grid, sel):
    sol, puz = ESTADO["sol"], ESTADO["puzzle"]
    wrong = erroneas(grid)
    cand = None
    if 0 <= sel < 81 and puz[sel] == 0 and grid[sel] != sol[sel]:
        cand = sel
    else:
        vacias = [i for i in range(81) if grid[i] == 0]
        if vacias:
            cand = random.choice(vacias)
        elif wrong:
            cand = wrong[0]
    if cand is None:
        return {"cell": -1, "value": 0, "wrong": wrong}
    return {"cell": cand, "value": sol[cand], "wrong": wrong}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _json(self, obj, code=200):
        data = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/":
            with open(ruta("index.html"), "rb") as fh:
                data = fh.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        elif u.path == "/api/new":
            d = parse_qs(u.query).get("d", ["medio"])[0]
            self._json({"puzzle": nueva_partida(d)})
        else:
            self._json({"error": "no encontrado"}, 404)

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        body = json.loads(self.rfile.read(n) or b"{}")
        p = urlparse(self.path).path
        if ESTADO["sol"] is None and p in ("/api/hint", "/api/solve", "/api/check"):
            return self._json({"error": "sin partida"}, 400)
        if p == "/api/ping":
            ULTIMO_PING["t"], ULTIMO_PING["visto"] = time.time(), True
            self._json({"ok": True})
        elif p == "/api/hint":
            self._json(pista(body["grid"], body.get("sel", -1)))
        elif p == "/api/solve":
            self._json({"solution": ESTADO["sol"]})
        elif p == "/api/check":
            self._json({"wrong": erroneas(body["grid"])})
        elif p == "/api/quit":
            self._json({"ok": True})
            threading.Thread(target=lambda: (time.sleep(0.3), os._exit(0))).start()
        else:
            self._json({"error": "no encontrado"}, 404)


def vigilante():
    """Cierra el programa cuando se cierra la pestaña del navegador."""
    inicio = time.time()
    while True:
        time.sleep(2)
        ahora = time.time()
        if ULTIMO_PING["visto"] and ahora - ULTIMO_PING["t"] > 12:
            os._exit(0)
        if not ULTIMO_PING["visto"] and ahora - inicio > 90:
            os._exit(0)


def main():
    srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    url = "http://127.0.0.1:%d/" % srv.server_address[1]
    threading.Thread(target=vigilante, daemon=True).start()
    threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    srv.serve_forever()


if __name__ == "__main__":
    main()
