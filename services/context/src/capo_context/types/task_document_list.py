"""Generated from Smithy shape ``com.amazonaws.context#TaskDocumentList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.task_document

TaskDocumentList: TypeAlias = list["capo_context.types.task_document.TaskDocument"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TaskDocumentList) -> list:
    import capo_context.types.task_document

    out: list = []
    for item in value:
        out.append(capo_context.types.task_document.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> TaskDocumentList:
    import capo_context.types.task_document

    out: TaskDocumentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.task_document.deserialize_cbor(item))
    return out


def redact_sensitive(value: TaskDocumentList) -> list[Any]:
    import capo_context.types.task_document

    return [capo_context.types.task_document.redact_sensitive(item) for item in value]
