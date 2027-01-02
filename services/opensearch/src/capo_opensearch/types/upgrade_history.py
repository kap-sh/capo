"""Generated from Smithy shape ``com.amazonaws.opensearch#UpgradeHistory``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.start_timestamp
    import capo_opensearch.types.upgrade_name
    import capo_opensearch.types.upgrade_status
    import capo_opensearch.types.upgrade_steps_list


class UpgradeHistory(TypedDict, closed=True):
    upgrade_name: NotRequired["capo_opensearch.types.upgrade_name.UpgradeName"]
    """<p>A string that describes the upgrade.</p>"""
    start_timestamp: NotRequired["capo_opensearch.types.start_timestamp.StartTimestamp"]
    """<p>UTC timestamp at which the upgrade API call was made, in the format <code>yyyy-MM-ddTHH:mm:ssZ</code>.</p>"""
    upgrade_status: NotRequired["capo_opensearch.types.upgrade_status.UpgradeStatus"]
    """<p> The current status of the upgrade. The status can take one of the following values: </p> <ul> <li> <p>In Progress</p> </li> <li> <p>Succeeded</p> </li> <li> <p>Succeeded with Issues</p> </li> <li> <p>Failed</p> </li> </ul>"""
    steps_list: NotRequired["capo_opensearch.types.upgrade_steps_list.UpgradeStepsList"]
    """<p>A list of each step performed as part of a specific upgrade or upgrade eligibility check.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpgradeHistory:
    out: UpgradeHistory = {}  # type: ignore[typeddict-item]
    if data.get("UpgradeName") is not None:
        out["upgrade_name"] = data["UpgradeName"]
    if data.get("StartTimestamp") is not None:
        import capo_opensearch.types.start_timestamp

        out["start_timestamp"] = (
            capo_opensearch.types.start_timestamp._deserialize_json(
                data["StartTimestamp"]
            )
        )
    if data.get("UpgradeStatus") is not None:
        import capo_opensearch.types.upgrade_status

        out["upgrade_status"] = capo_opensearch.types.upgrade_status._deserialize_json(
            data["UpgradeStatus"]
        )
    if data.get("StepsList") is not None:
        import capo_opensearch.types.upgrade_steps_list

        out["steps_list"] = capo_opensearch.types.upgrade_steps_list._deserialize_json(
            data["StepsList"]
        )
    return out
