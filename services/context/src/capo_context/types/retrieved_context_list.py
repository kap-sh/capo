"""Generated from Smithy shape ``com.amazonaws.context#RetrievedContextList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.retrieved_context

RetrievedContextList: TypeAlias = list[
    "capo_context.types.retrieved_context.RetrievedContext"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RetrievedContextList:
    import capo_context.types.retrieved_context

    out: RetrievedContextList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.retrieved_context._deserialize_cbor(item))
    return out


def _redact_sensitive(value: RetrievedContextList) -> list[Any]:
    import capo_context.types.retrieved_context

    return [
        capo_context.types.retrieved_context._redact_sensitive(item) for item in value
    ]
