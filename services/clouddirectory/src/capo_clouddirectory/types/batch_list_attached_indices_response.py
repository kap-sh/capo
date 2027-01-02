"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchListAttachedIndicesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.index_attachment_list
    import capo_clouddirectory.types.next_token


class BatchListAttachedIndicesResponse(TypedDict, closed=True):
    index_attachments: NotRequired[
        "capo_clouddirectory.types.index_attachment_list.IndexAttachmentList"
    ]
    """<p>The indices attached to the specified object.</p>"""
    next_token: NotRequired["capo_clouddirectory.types.next_token.NextToken"]
    """<p>The pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchListAttachedIndicesResponse:
    out: BatchListAttachedIndicesResponse = {}  # type: ignore[typeddict-item]
    if data.get("IndexAttachments") is not None:
        import capo_clouddirectory.types.index_attachment_list

        out["index_attachments"] = (
            capo_clouddirectory.types.index_attachment_list._deserialize_json(
                data["IndexAttachments"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
