"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#RulePreviewTotal``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_compute_optimizer_automation.errors import DeserializationError

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.estimated_monthly_savings


class RulePreviewTotal(TypedDict, closed=True):
    recommended_action_count: "int"
    """<p>The total number of recommended actions matching the rule preview configuration.</p>"""
    estimated_monthly_savings: "capo_compute_optimizer_automation.types.estimated_monthly_savings.EstimatedMonthlySavings"


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RulePreviewTotal:
    out: RulePreviewTotal = {}  # type: ignore[typeddict-item]
    if data.get("recommendedActionCount") is not None:
        out["recommended_action_count"] = data["recommendedActionCount"]
    else:
        out["recommended_action_count"] = 0
    if data.get("estimatedMonthlySavings") is not None:
        import capo_compute_optimizer_automation.types.estimated_monthly_savings

        out["estimated_monthly_savings"] = (
            capo_compute_optimizer_automation.types.estimated_monthly_savings._deserialize_aws_json_1_0(
                data["estimatedMonthlySavings"]
            )
        )
    else:
        raise DeserializationError(
            "RulePreviewTotal.estimated_monthly_savings required"
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> RulePreviewTotal:
    out: RulePreviewTotal = {}  # type: ignore[typeddict-item]
    if data.get("recommendedActionCount") is not None:
        out["recommended_action_count"] = data["recommendedActionCount"]
    else:
        out["recommended_action_count"] = 0
    if data.get("estimatedMonthlySavings") is not None:
        import capo_compute_optimizer_automation.types.estimated_monthly_savings

        out["estimated_monthly_savings"] = (
            capo_compute_optimizer_automation.types.estimated_monthly_savings._deserialize_cbor(
                data["estimatedMonthlySavings"]
            )
        )
    else:
        raise DeserializationError(
            "RulePreviewTotal.estimated_monthly_savings required"
        )
    return out
