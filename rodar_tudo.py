"""Roda todos os experimentos na ordem certa e para no primeiro erro."""

import subprocess
import sys
import time
from pathlib import Path

BASE = Path(__file__).resolve().parent
ETAPAS = [
    "a1_rrl.py",
    "a2_mediana.py",
    "a3_a4_frequencia.py",
    "b_morfologia.py",
    "c_pipeline.py",
    "figuras_a.py",  # usa arquivos gerados pelas etapas A1 a A3
]

inicio = time.perf_counter()
for etapa in ETAPAS:
    print(f"\n=== {etapa}", flush=True)
    if subprocess.run([sys.executable, str(BASE / etapa)], cwd=BASE).returncode != 0:
        sys.exit(f"Falhou em {etapa}.")
print(f"\nPronto em {time.perf_counter() - inicio:.0f} s. Figuras em figs/, números em res/.")
