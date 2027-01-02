"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#GetUpgradeStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.upgrade_name
    import capo_elasticsearch_service.types.upgrade_status
    import capo_elasticsearch_service.types.upgrade_step


class GetUpgradeStatusResponse(TypedDict, closed=True):
    upgrade_step: NotRequired[
        "capo_elasticsearch_service.types.upgrade_step.UpgradeStep"
    ]
    """<p> Represents one of 3 steps that an Upgrade or Upgrade Eligibility Check does through: <ul> <li>PreUpgradeCheck</li> <li>Snapshot</li> <li>Upgrade</li> </ul> </p>"""
    step_status: NotRequired[
        "capo_elasticsearch_service.types.upgrade_status.UpgradeStatus"
    ]
    """<p> One of 4 statuses that a step can go through returned as part of the <code> <a>GetUpgradeStatusResponse</a> </code> object. The status can take one of the following values: <ul> <li>In Progress</li> <li>Succeeded</li> <li>Succeeded with Issues</li> <li>Failed</li> </ul> </p>"""
    upgrade_name: NotRequired[
        "capo_elasticsearch_service.types.upgrade_name.UpgradeName"
    ]
    """<p>A string that describes the update briefly</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetUpgradeStatusResponse:
    out: GetUpgradeStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("UpgradeStep") is not None:
        import capo_elasticsearch_service.types.upgrade_step

        out["upgrade_step"] = (
            capo_elasticsearch_service.types.upgrade_step._deserialize_json(
                data["UpgradeStep"]
            )
        )
    if data.get("StepStatus") is not None:
        import capo_elasticsearch_service.types.upgrade_status

        out["step_status"] = (
            capo_elasticsearch_service.types.upgrade_status._deserialize_json(
                data["StepStatus"]
            )
        )
    if data.get("UpgradeName") is not None:
        out["upgrade_name"] = data["UpgradeName"]
    return out
