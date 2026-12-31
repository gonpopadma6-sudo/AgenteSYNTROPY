"""Os testes pegam erros? Copia a v004 para uma pasta temporaria, estraga uma coisa por vez e roda os testes."""
import sys, shutil, subprocess, tempfile, pathlib
from concurrent.futures import ThreadPoolExecutor
src=pathlib.Path(sys.argv[1])
erros={
 "empate volta para um lado":('return a if r[a][2] > r[b][2] + EMPATE else "empate"','return a if a != "juntos" or r[a][2] > r[b][2] + EMPATE else "empate"'),
 "sem teto":('if x + y <= p["teto"] + 1e-9]',']'),
 "escolha ignora criticos":("os_dois * (1 - acha_c[area])","os_dois"),
 "fila sem rendimento menor":("falta *= 1 - chance","pass"),
 "atrapalha vira nao muda":('"atrapalha" if d < -limite','"nao muda" if d < -limite'),
 "fichas com versao antiga":None}
def roda(it):
    nome,par=it
    with tempfile.TemporaryDirectory() as t:
        t=pathlib.Path(t)
        for f in src.iterdir():
            if f.is_file(): shutil.copy(f,t)
        f=t/("syntropy_core.py" if par else "ideias.jsonld"); a,b=par or ("piloto-v004","piloto-v003")
        x=f.read_text(encoding="utf-8"); assert a in x,nome; f.write_text(x.replace(a,b),encoding="utf-8")
        r=subprocess.run([sys.executable,"testes.py"],cwd=t,capture_output=True,text=True,encoding="utf-8")
        return nome,"PEGO" if r.returncode else "PASSOU SEM SER VISTO",[l for l in r.stderr.splitlines() if l.startswith(("FAIL","ERROR"))]
with ThreadPoolExecutor(3) as e:
    for r in e.map(roda,erros.items()): print(*r)
