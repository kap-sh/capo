"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveActionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.agentic_retrieve_action

AgenticRetrieveActionList: TypeAlias = list[
    "capo_context.types.agentic_retrieve_action.AgenticRetrieveAction"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticRetrieveActionList) -> list:
    import capo_context.types.agentic_retrieve_action

    out: list = []
    for item in value:
        out.append(capo_context.types.agentic_retrieve_action.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> AgenticRetrieveActionList:
    import capo_context.types.agentic_retrieve_action

    out: AgenticRetrieveActionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.agentic_retrieve_action.deserialize_cbor(item))
    return out


def redact_sensitive(value: AgenticRetrieveActionList) -> list[Any]:
    import capo_context.types.agentic_retrieve_action

    return [
        capo_context.types.agentic_retrieve_action.redact_sensitive(item)
        for item in value
    ]
