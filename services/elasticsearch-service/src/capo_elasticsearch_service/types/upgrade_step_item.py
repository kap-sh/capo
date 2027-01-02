"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#UpgradeStepItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.double
    import capo_elasticsearch_service.types.issues
    import capo_elasticsearch_service.types.upgrade_status
    import capo_elasticsearch_service.types.upgrade_step


class UpgradeStepItem(TypedDict, closed=True):
    upgrade_step: NotRequired[
        "capo_elasticsearch_service.types.upgrade_step.UpgradeStep"
    ]
    """<p> Represents one of 3 steps that an Upgrade or Upgrade Eligibility Check does through: <ul> <li>PreUpgradeCheck</li> <li>Snapshot</li> <li>Upgrade</li> </ul> </p>"""
    upgrade_step_status: NotRequired[
        "capo_elasticsearch_service.types.upgrade_status.UpgradeStatus"
    ]
    """<p> The status of a particular step during an upgrade. The status can take one of the following values: <ul> <li>In Progress</li> <li>Succeeded</li> <li>Succeeded with Issues</li> <li>Failed</li> </ul> </p>"""
    issues: NotRequired["capo_elasticsearch_service.types.issues.Issues"]
    """<p>A list of strings containing detailed information about the errors encountered in a particular step.</p>"""
    progress_percent: NotRequired["capo_elasticsearch_service.types.double.Double"]
    """<p>The Floating point value representing progress percentage of a particular step.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpgradeStepItem:
    out: UpgradeStepItem = {}  # type: ignore[typeddict-item]
    if data.get("UpgradeStep") is not None:
        import capo_elasticsearch_service.types.upgrade_step

        out["upgrade_step"] = (
            capo_elasticsearch_service.types.upgrade_step._deserialize_json(
                data["UpgradeStep"]
            )
        )
    if data.get("UpgradeStepStatus") is not None:
        import capo_elasticsearch_service.types.upgrade_status

        out["upgrade_step_status"] = (
            capo_elasticsearch_service.types.upgrade_status._deserialize_json(
                data["UpgradeStepStatus"]
            )
        )
    if data.get("Issues") is not None:
        import capo_elasticsearch_service.types.issues

        out["issues"] = capo_elasticsearch_service.types.issues._deserialize_json(
            data["Issues"]
        )
    if data.get("ProgressPercent") is not None:
        out["progress_percent"] = float(data["ProgressPercent"])
    return out
