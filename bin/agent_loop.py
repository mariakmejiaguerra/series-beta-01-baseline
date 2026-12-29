"""El while con infulas. Un agente es esto: llamar al modelo, ejecutar lo que pida, repetir.

Un paso es una llamada al modelo (más las herramientas que pida). Un agente es un while de hasta max_steps pasos.
Una tarea (una secuencia) usa dos agentes: Explorer y Critic. Ver el glosario del README."""

MAX_TOKENS = 8000      # por llamada; incluye los bloques `thinking`, que Haiku 5.5 emite aunque no se pidan


def agent_loop(client, model, system, user, tools=None, impls=None,
               max_steps=8, on_event=None):
    emit = on_event or (lambda e: None)
    impls = impls or {}
    messages = [{"role": "user", "content": user}]
    tok_in = tok_out = 0
    step = 0

    while step < max_steps:                      # <- el while
        step += 1
        emit({"type": "model_call", "step": step})
        kwargs = dict(model=model, max_tokens=MAX_TOKENS, system=system, messages=messages)
        if tools:
            kwargs["tools"] = tools
        resp = client.messages.create(**kwargs)

        tok_in += resp.usage.input_tokens
        tok_out += resp.usage.output_tokens
        emit({"type": "tokens", "in": resp.usage.input_tokens,
              "out": resp.usage.output_tokens,
              "stop_reason": resp.stop_reason,                  # por qué paró el modelo, tal cual
              "blocks": [blk.type for blk in resp.content]})    # en qué se gastaron los tokens
        messages.append({"role": "assistant", "content": resp.content})

        if resp.stop_reason != "tool_use":       # el modelo dijo "terminé"
            text = "".join(b.text for b in resp.content if b.type == "text")
            emit({"type": "done", "step": step, "text": text,
                  "stop_reason": resp.stop_reason})
            return {"text": text, "steps": step, "stopped": resp.stop_reason,
                    "tokens_in": tok_in, "tokens_out": tok_out}

        results = []
        for b in resp.content:
            if b.type != "tool_use":
                continue
            emit({"type": "tool_call", "name": b.name, "args": b.input})
            try:
                out = impls[b.name](**b.input)
            except Exception as e:
                out = f"error: {e}"
            emit({"type": "tool_result", "name": b.name, "result": str(out)})
            results.append({"type": "tool_result", "tool_use_id": b.id,
                            "content": str(out)})
        messages.append({"role": "user", "content": results})

    emit({"type": "done", "step": step, "text": ""})
    return {"text": "", "steps": step, "stopped": "max_steps",
            "tokens_in": tok_in, "tokens_out": tok_out}
