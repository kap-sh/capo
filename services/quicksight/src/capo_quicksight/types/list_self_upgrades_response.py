"""Generated from Smithy shape ``com.amazonaws.quicksight#ListSelfUpgradesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.self_upgrade_request_detail_list
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class ListSelfUpgradesResponse(TypedDict, closed=True):
    self_upgrade_request_details: NotRequired[
        "capo_quicksight.types.self_upgrade_request_detail_list.SelfUpgradeRequestDetailList"
    ]
    """<p>A list of self-upgrade request details.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSelfUpgradesResponse:
    out: ListSelfUpgradesResponse = {}  # type: ignore[typeddict-item]
    if data.get("SelfUpgradeRequestDetails") is not None:
        import capo_quicksight.types.self_upgrade_request_detail_list

        out["self_upgrade_request_details"] = (
            capo_quicksight.types.self_upgrade_request_detail_list._deserialize_json(
                data["SelfUpgradeRequestDetails"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
