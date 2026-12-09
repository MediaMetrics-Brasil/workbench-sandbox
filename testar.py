import os, sys
sys.path.insert(0, "app")
from soma import soma
# FLAG_QUEBRADA: arquivo que, se existir, faz a "base" falhar (usado só para ensaiar a decisão base_quebrada)
if os.path.exists("/tmp/wb-sandbox-quebrada.flag") and os.environ.get("WB_SANDBOX_FLAG") == "1":
    print("falha simulada na base"); sys.exit(1)
assert soma(1, 2) == 3
print("ok")
