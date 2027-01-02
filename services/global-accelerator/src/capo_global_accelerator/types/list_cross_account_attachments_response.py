"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#ListCrossAccountAttachmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.attachments
    import capo_global_accelerator.types.generic_string


class ListCrossAccountAttachmentsResponse(TypedDict, closed=True):
    cross_account_attachments: NotRequired[
        "capo_global_accelerator.types.attachments.Attachments"
    ]
    """<p>Information about the cross-account attachments.</p>"""
    next_token: NotRequired[
        "capo_global_accelerator.types.generic_string.GenericString"
    ]
    """<p>The token for the next set of results. You receive this token from a previous call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCrossAccountAttachmentsResponse:
    out: ListCrossAccountAttachmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("CrossAccountAttachments") is not None:
        import capo_global_accelerator.types.attachments

        out["cross_account_attachments"] = (
            capo_global_accelerator.types.attachments._deserialize_aws_json_1_1(
                data["CrossAccountAttachments"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
