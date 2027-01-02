"""Generated from Smithy shape ``com.amazonaws.context#InputDocumentList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.input_document

InputDocumentList: TypeAlias = list["capo_context.types.input_document.InputDocument"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InputDocumentList) -> list:
    import capo_context.types.input_document

    out: list = []
    for item in value:
        out.append(capo_context.types.input_document._serialize_cbor(item))
    return out


def _redact_sensitive(value: InputDocumentList) -> list[Any]:
    import capo_context.types.input_document

    return [capo_context.types.input_document._redact_sensitive(item) for item in value]
