"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateSelfUpgradeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.self_upgrade_request_detail
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class UpdateSelfUpgradeResponse(TypedDict, closed=True):
    self_upgrade_request_detail: NotRequired[
        "capo_quicksight.types.self_upgrade_request_detail.SelfUpgradeRequestDetail"
    ]
    """<p>Details of the updated self-upgrade request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateSelfUpgradeResponse:
    out: UpdateSelfUpgradeResponse = {}  # type: ignore[typeddict-item]
    if data.get("SelfUpgradeRequestDetail") is not None:
        import capo_quicksight.types.self_upgrade_request_detail

        out["self_upgrade_request_detail"] = (
            capo_quicksight.types.self_upgrade_request_detail._deserialize_json(
                data["SelfUpgradeRequestDetail"]
            )
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
