"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#InputSessionStateSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.active_context_list
    import capo_lex_models_v2.types.runtime_hints
    import capo_lex_models_v2.types.string_map


class InputSessionStateSpecification(TypedDict, closed=True):
    session_attributes: NotRequired["capo_lex_models_v2.types.string_map.StringMap"]
    """<p>Session attributes for the session state.</p>"""
    active_contexts: NotRequired[
        "capo_lex_models_v2.types.active_context_list.ActiveContextList"
    ]
    """<p>Active contexts for the session state.</p>"""
    runtime_hints: NotRequired["capo_lex_models_v2.types.runtime_hints.RuntimeHints"]
    """<p>Runtime hints for the session state.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InputSessionStateSpecification:
    out: InputSessionStateSpecification = {}  # type: ignore[typeddict-item]
    if data.get("sessionAttributes") is not None:
        import capo_lex_models_v2.types.string_map

        out["session_attributes"] = (
            capo_lex_models_v2.types.string_map._deserialize_json(
                data["sessionAttributes"]
            )
        )
    if data.get("activeContexts") is not None:
        import capo_lex_models_v2.types.active_context_list

        out["active_contexts"] = (
            capo_lex_models_v2.types.active_context_list._deserialize_json(
                data["activeContexts"]
            )
        )
    if data.get("runtimeHints") is not None:
        import capo_lex_models_v2.types.runtime_hints

        out["runtime_hints"] = capo_lex_models_v2.types.runtime_hints._deserialize_json(
            data["runtimeHints"]
        )
    return out
