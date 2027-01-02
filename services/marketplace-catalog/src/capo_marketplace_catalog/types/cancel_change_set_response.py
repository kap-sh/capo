"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#CancelChangeSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.arn
    import capo_marketplace_catalog.types.resource_id


class CancelChangeSetResponse(TypedDict, closed=True):
    change_set_id: NotRequired["capo_marketplace_catalog.types.resource_id.ResourceId"]
    """<p>The unique identifier for the change set referenced in this request.</p>"""
    change_set_arn: NotRequired["capo_marketplace_catalog.types.arn.ARN"]
    """<p>The ARN associated with the change set referenced in this request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CancelChangeSetResponse:
    out: CancelChangeSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("ChangeSetId") is not None:
        out["change_set_id"] = data["ChangeSetId"]
    if data.get("ChangeSetArn") is not None:
        out["change_set_arn"] = data["ChangeSetArn"]
    return out
