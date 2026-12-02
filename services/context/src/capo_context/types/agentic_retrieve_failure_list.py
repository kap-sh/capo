"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveFailureList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.agentic_retrieve_failure

AgenticRetrieveFailureList: TypeAlias = list[
    "capo_context.types.agentic_retrieve_failure.AgenticRetrieveFailure"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticRetrieveFailureList) -> list:
    import capo_context.types.agentic_retrieve_failure

    out: list = []
    for item in value:
        out.append(capo_context.types.agentic_retrieve_failure.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> AgenticRetrieveFailureList:
    import capo_context.types.agentic_retrieve_failure

    out: AgenticRetrieveFailureList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.agentic_retrieve_failure.deserialize_cbor(item))
    return out


def redact_sensitive(value: AgenticRetrieveFailureList) -> list[Any]:
    import capo_context.types.agentic_retrieve_failure

    return [
        capo_context.types.agentic_retrieve_failure.redact_sensitive(item)
        for item in value
    ]
