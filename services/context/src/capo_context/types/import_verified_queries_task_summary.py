"""Generated from Smithy shape ``com.amazonaws.context#ImportVerifiedQueriesTaskSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.task_document_list


class ImportVerifiedQueriesTaskSummary(TypedDict, closed=True):
    documents: "capo_context.types.task_document_list.TaskDocumentList"
    """<p>Names and sizes, in request order.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ImportVerifiedQueriesTaskSummary) -> dict:
    out: dict = {}
    import capo_context.types.task_document_list

    out["documents"] = capo_context.types.task_document_list.serialize_cbor(
        value["documents"]
    )
    return out


def deserialize_cbor(data: dict) -> ImportVerifiedQueriesTaskSummary:
    out: ImportVerifiedQueriesTaskSummary = {}  # type: ignore[typeddict-item]
    if data.get("documents") is not None:
        import capo_context.types.task_document_list

        out["documents"] = capo_context.types.task_document_list.deserialize_cbor(
            data["documents"]
        )
    else:
        out["documents"] = []
    return out


def redact_sensitive(value: ImportVerifiedQueriesTaskSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "documents" in value:
        import capo_context.types.task_document_list

        out["documents"] = capo_context.types.task_document_list.redact_sensitive(
            value["documents"]
        )
    return out
