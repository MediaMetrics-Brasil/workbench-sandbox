import os, sys
sys.path.insert(0, "app")
from soma import soma
# Só para ensaiar a decisão `base_quebrada`: com WB_SANDBOX_FALHA apontando para um arquivo que existe, a suíte falha.
f = os.environ.get("WB_SANDBOX_FALHA")
if f and os.path.exists(f):
    print("falha simulada na base"); sys.exit(1)
assert soma(1, 2) == 3
print("ok")
