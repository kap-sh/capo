"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeSelfUpgradeConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.self_upgrade_configuration
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class DescribeSelfUpgradeConfigurationResponse(TypedDict, closed=True):
    self_upgrade_configuration: NotRequired[
        "capo_quicksight.types.self_upgrade_configuration.SelfUpgradeConfiguration"
    ]
    """<p>The self-upgrade configuration for the Quick account.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeSelfUpgradeConfigurationResponse:
    out: DescribeSelfUpgradeConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("SelfUpgradeConfiguration") is not None:
        import capo_quicksight.types.self_upgrade_configuration

        out["self_upgrade_configuration"] = (
            capo_quicksight.types.self_upgrade_configuration._deserialize_json(
                data["SelfUpgradeConfiguration"]
            )
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
