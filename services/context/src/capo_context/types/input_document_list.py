"""Generated from Smithy shape ``com.amazonaws.context#InputDocumentList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.input_document

InputDocumentList: TypeAlias = list["capo_context.types.input_document.InputDocument"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: InputDocumentList) -> list:
    import capo_context.types.input_document

    out: list = []
    for item in value:
        out.append(capo_context.types.input_document.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> InputDocumentList:
    import capo_context.types.input_document

    out: InputDocumentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.input_document.deserialize_cbor(item))
    return out


def redact_sensitive(value: InputDocumentList) -> list[Any]:
    import capo_context.types.input_document

    return [capo_context.types.input_document.redact_sensitive(item) for item in value]
