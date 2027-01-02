"""Generated from Smithy shape ``com.amazonaws.clouddirectory#BatchListIndexResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.index_attachment_list
    import capo_clouddirectory.types.next_token


class BatchListIndexResponse(TypedDict, closed=True):
    index_attachments: NotRequired[
        "capo_clouddirectory.types.index_attachment_list.IndexAttachmentList"
    ]
    """<p>The objects and indexed values attached to the index.</p>"""
    next_token: NotRequired["capo_clouddirectory.types.next_token.NextToken"]
    """<p>The pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchListIndexResponse:
    out: BatchListIndexResponse = {}  # type: ignore[typeddict-item]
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
