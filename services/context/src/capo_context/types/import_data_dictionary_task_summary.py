"""Generated from Smithy shape ``com.amazonaws.context#ImportDataDictionaryTaskSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.task_document_list


class ImportDataDictionaryTaskSummary(TypedDict, closed=True):
    documents: "capo_context.types.task_document_list.TaskDocumentList"
    """<p>The names and sizes of the documents, in request order.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ImportDataDictionaryTaskSummary) -> dict:
    out: dict = {}
    import capo_context.types.task_document_list

    out["documents"] = capo_context.types.task_document_list.serialize_cbor(
        value["documents"]
    )
    return out


def deserialize_cbor(data: dict) -> ImportDataDictionaryTaskSummary:
    out: ImportDataDictionaryTaskSummary = {}  # type: ignore[typeddict-item]
    if data.get("documents") is not None:
        import capo_context.types.task_document_list

        out["documents"] = capo_context.types.task_document_list.deserialize_cbor(
            data["documents"]
        )
    else:
        out["documents"] = []
    return out


def redact_sensitive(value: ImportDataDictionaryTaskSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "documents" in value:
        import capo_context.types.task_document_list

        out["documents"] = capo_context.types.task_document_list.redact_sensitive(
            value["documents"]
        )
    return out
