"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateSelfUpgradeConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.namespace
    import capo_quicksight.types.self_upgrade_status


class UpdateSelfUpgradeConfigurationRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the Quick self-upgrade configuration that you want to update.</p>"""
    namespace: "capo_quicksight.types.namespace.Namespace"
    """<p>The Quick namespace that you want to update the Quick self-upgrade configuration for.</p>"""
    self_upgrade_status: "capo_quicksight.types.self_upgrade_status.SelfUpgradeStatus"
    """<p>The self-upgrade status that you want to set for the Quick account.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateSelfUpgradeConfigurationRequest) -> dict:
    out: dict = {}
    import capo_quicksight.types.self_upgrade_status

    out["SelfUpgradeStatus"] = (
        capo_quicksight.types.self_upgrade_status._serialize_json(
            value["self_upgrade_status"]
        )
    )
    return out
