"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveWarningList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.agentic_retrieve_warning

AgenticRetrieveWarningList: TypeAlias = list[
    "capo_context.types.agentic_retrieve_warning.AgenticRetrieveWarning"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticRetrieveWarningList) -> list:
    import capo_context.types.agentic_retrieve_warning

    out: list = []
    for item in value:
        out.append(capo_context.types.agentic_retrieve_warning.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> AgenticRetrieveWarningList:
    import capo_context.types.agentic_retrieve_warning

    out: AgenticRetrieveWarningList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.agentic_retrieve_warning.deserialize_cbor(item))
    return out


def redact_sensitive(value: AgenticRetrieveWarningList) -> list[Any]:
    import capo_context.types.agentic_retrieve_warning

    return [
        capo_context.types.agentic_retrieve_warning.redact_sensitive(item)
        for item in value
    ]
