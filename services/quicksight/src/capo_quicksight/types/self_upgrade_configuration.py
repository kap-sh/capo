"""Generated from Smithy shape ``com.amazonaws.quicksight#SelfUpgradeConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.self_upgrade_status


class SelfUpgradeConfiguration(TypedDict, closed=True):
    self_upgrade_status: NotRequired[
        "capo_quicksight.types.self_upgrade_status.SelfUpgradeStatus"
    ]
    """<p>Status set for the self-upgrade configuration for the Quick account. It can contain the following values:</p> <ul> <li> <p> <code>AUTO_APPROVAL</code>: All the self-upgrade requests will be auto approved.</p> </li> <li> <p> <code>ADMIN_APPROVAL</code>: All the self-upgrade requests will require admin approval.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SelfUpgradeConfiguration:
    out: SelfUpgradeConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("SelfUpgradeStatus") is not None:
        import capo_quicksight.types.self_upgrade_status

        out["self_upgrade_status"] = (
            capo_quicksight.types.self_upgrade_status._deserialize_json(
                data["SelfUpgradeStatus"]
            )
        )
    return out
