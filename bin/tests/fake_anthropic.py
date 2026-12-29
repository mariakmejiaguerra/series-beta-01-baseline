"""Cliente falso de Anthropic: permite correr el harness completo sin API, sin red y sin costo.

Es determinista y deliberadamente tonto:
- El Explorer marca cualquier 6-mer que se repita.
- El Critic verifica con la herramienta real (count_motif) y dice SOBREVIVE si aparece >= 3 veces.

Sirve para comprobar que las piezas del harness (el while, las herramientas,
el cuaderno, los archivos de la corrida, el TUI) funcionan juntas.

MODE["explorer"]:
  "normal"   -> el Explorer termina su respuesta
  "truncate" -> la respuesta del Explorer se corta por max_tokens

MODE["critic"]:
  "normal"   -> el Critic termina con un veredicto
  "truncate" -> la respuesta final del Critic se corta por max_tokens (sin veredicto)
  "loop"     -> el Critic pide herramientas sin parar (agota max_steps)
"""
import json
import re
import time
from types import SimpleNamespace as NS

MODE = {"critic": "normal", "explorer": "normal"}
DELAY = 0.0         # segundos de pausa por llamada (para que un demo se vea en movimiento)
CALLS = []          # cada llamada al "modelo": rol, prompt, max_tokens, temperature


def _usage():
    return NS(input_tokens=120, output_tokens=40)


def _text(text, stop="end_turn"):
    return NS(content=[NS(type="text", text=text)], stop_reason=stop, usage=_usage())


def _tool_use(tool_id, name, args):
    block = NS(type="tool_use", id=tool_id, name=name, input=args)
    return NS(content=[block], stop_reason="tool_use", usage=_usage())


def _repeated_6mer(dna):
    seen = {}
    for i in range(len(dna) - 5):
        kmer = dna[i:i + 6]
        seen[kmer] = seen.get(kmer, 0) + 1
    repeated = [k for k, n in seen.items() if n >= 2]
    return repeated[0] if repeated else None


class _Messages:
    def create(self, **kw):
        if DELAY:
            time.sleep(DELAY)
        msgs, tools = kw["messages"], kw.get("tools")
        prompt = msgs[0]["content"]
        CALLS.append({"role": "critic" if tools else "explorer", "prompt": prompt,
                      "max_tokens": kw["max_tokens"], "temperature": kw.get("temperature")})

        if not tools:                                        # --- Explorer
            dna = re.search(r"Secuencia a examinar \(id=[^)]*\):\n([ACGT]+)", prompt).group(1)
            if MODE["explorer"] == "truncate":
                return _text("Veo una repetición que parece relevante porque se rep", stop="max_tokens")
            motif = _repeated_6mer(dna)
            return _text(f"Veo una repetición. MOTIVO={motif}" if motif
                         else "No veo nada interesante.")

        dna = re.search(r"Secuencia \(id=[^)]*\):\n([ACGT]+)", prompt).group(1)   # --- Critic
        found = re.search(r"MOTIVO=([ACGT]+)", prompt)

        if MODE["critic"] == "loop":
            return _tool_use(f"t{len(msgs)}", "check_alphabet", {"dna": dna})

        if len(msgs) == 1:                                   # primera vuelta: pide la herramienta
            if not found:
                return _text("No hay motivo que verificar. DESCARTADO")
            return _tool_use("t1", "count_motif", {"dna": dna, "motif": found.group(1)})

        result = json.loads(msgs[-1]["content"][0]["content"])   # segunda vuelta: ya hay resultado
        if MODE["critic"] == "truncate":
            return _text("Calculé el conteo con count_motif y el motivo aparece repetido, lo que sug",
                         stop="max_tokens")
        verdict = "SOBREVIVE" if result["count"] >= 3 else "DESCARTADO"
        return _text(f"count_motif dio {result['count']} apariciones. {verdict}")


class FakeAnthropic:
    def __init__(self, *args, **kwargs):
        self.messages = _Messages()
