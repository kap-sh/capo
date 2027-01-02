"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#UploadDocumentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch_domain.types.adds
    import capo_cloudsearch_domain.types.deletes
    import capo_cloudsearch_domain.types.document_service_warnings
    import capo_cloudsearch_domain.types.string


class UploadDocumentsResponse(TypedDict, closed=True):
    status: NotRequired["capo_cloudsearch_domain.types.string.String"]
    """<p>The status of an <code>UploadDocumentsRequest</code>.</p>"""
    adds: "capo_cloudsearch_domain.types.adds.Adds"
    """<p>The number of documents that were added to the search domain.</p>"""
    deletes: "capo_cloudsearch_domain.types.deletes.Deletes"
    """<p>The number of documents that were deleted from the search domain.</p>"""
    warnings: NotRequired[
        "capo_cloudsearch_domain.types.document_service_warnings.DocumentServiceWarnings"
    ]
    """<p>Any warnings returned by the document service about the documents being uploaded.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UploadDocumentsResponse:
    out: UploadDocumentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("adds") is not None:
        out["adds"] = data["adds"]
    else:
        out["adds"] = 0
    if data.get("deletes") is not None:
        out["deletes"] = data["deletes"]
    else:
        out["deletes"] = 0
    if data.get("warnings") is not None:
        import capo_cloudsearch_domain.types.document_service_warnings

        out["warnings"] = (
            capo_cloudsearch_domain.types.document_service_warnings._deserialize_json(
                data["warnings"]
            )
        )
    return out
