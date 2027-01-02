"""Generated from Smithy shape ``com.amazonaws.drs#GetRecoveryPlanRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_drs.types.strict_drsarn


class GetRecoveryPlanRequest(TypedDict, closed=True):
    recovery_plan_arn: "capo_drs.types.strict_drsarn.StrictDRSARN"
    """<p>The ARN of the Recovery Plan to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetRecoveryPlanRequest) -> dict:
    out: dict = {}
    out["recoveryPlanArn"] = value["recovery_plan_arn"]
    return out
