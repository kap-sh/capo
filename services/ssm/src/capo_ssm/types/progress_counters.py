"""Generated from Smithy shape ``com.amazonaws.ssm#ProgressCounters``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.integer


class ProgressCounters(TypedDict, closed=True):
    total_steps: "capo_ssm.types.integer.Integer"
    """<p>The total number of steps run in all specified Amazon Web Services Regions and Amazon Web Services accounts for the current Automation execution.</p>"""
    success_steps: "capo_ssm.types.integer.Integer"
    """<p>The total number of steps that successfully completed in all specified Amazon Web Services Regions and Amazon Web Services accounts for the current Automation execution.</p>"""
    failed_steps: "capo_ssm.types.integer.Integer"
    """<p>The total number of steps that failed to run in all specified Amazon Web Services Regions and Amazon Web Services accounts for the current Automation execution.</p>"""
    cancelled_steps: "capo_ssm.types.integer.Integer"
    """<p>The total number of steps that the system cancelled in all specified Amazon Web Services Regions and Amazon Web Services accounts for the current Automation execution.</p>"""
    timed_out_steps: "capo_ssm.types.integer.Integer"
    """<p>The total number of steps that timed out in all specified Amazon Web Services Regions and Amazon Web Services accounts for the current Automation execution.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProgressCounters:
    out: ProgressCounters = {}  # type: ignore[typeddict-item]
    if data.get("TotalSteps") is not None:
        out["total_steps"] = data["TotalSteps"]
    else:
        out["total_steps"] = 0
    if data.get("SuccessSteps") is not None:
        out["success_steps"] = data["SuccessSteps"]
    else:
        out["success_steps"] = 0
    if data.get("FailedSteps") is not None:
        out["failed_steps"] = data["FailedSteps"]
    else:
        out["failed_steps"] = 0
    if data.get("CancelledSteps") is not None:
        out["cancelled_steps"] = data["CancelledSteps"]
    else:
        out["cancelled_steps"] = 0
    if data.get("TimedOutSteps") is not None:
        out["timed_out_steps"] = data["TimedOutSteps"]
    else:
        out["timed_out_steps"] = 0
    return out
