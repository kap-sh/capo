"""Generated from Smithy shape ``com.amazonaws.opensearch#GetUpgradeStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.upgrade_name
    import capo_opensearch.types.upgrade_status
    import capo_opensearch.types.upgrade_step


class GetUpgradeStatusResponse(TypedDict, closed=True):
    upgrade_step: NotRequired["capo_opensearch.types.upgrade_step.UpgradeStep"]
    """<p>One of three steps that an upgrade or upgrade eligibility check goes through.</p>"""
    step_status: NotRequired["capo_opensearch.types.upgrade_status.UpgradeStatus"]
    """<p>The status of the current step that an upgrade is on.</p>"""
    upgrade_name: NotRequired["capo_opensearch.types.upgrade_name.UpgradeName"]
    """<p>A string that describes the update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetUpgradeStatusResponse:
    out: GetUpgradeStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("UpgradeStep") is not None:
        import capo_opensearch.types.upgrade_step

        out["upgrade_step"] = capo_opensearch.types.upgrade_step._deserialize_json(
            data["UpgradeStep"]
        )
    if data.get("StepStatus") is not None:
        import capo_opensearch.types.upgrade_status

        out["step_status"] = capo_opensearch.types.upgrade_status._deserialize_json(
            data["StepStatus"]
        )
    if data.get("UpgradeName") is not None:
        out["upgrade_name"] = data["UpgradeName"]
    return out
