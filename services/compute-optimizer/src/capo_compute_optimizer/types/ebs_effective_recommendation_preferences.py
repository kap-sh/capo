"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#EBSEffectiveRecommendationPreferences``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.ebs_savings_estimation_mode
    import capo_compute_optimizer.types.look_back_period_preference


class EBSEffectiveRecommendationPreferences(TypedDict, closed=True):
    savings_estimation_mode: NotRequired[
        "capo_compute_optimizer.types.ebs_savings_estimation_mode.EBSSavingsEstimationMode"
    ]
    """<p> Describes the savings estimation mode preference applied for calculating savings opportunity for Amazon EBS volumes. </p>"""
    look_back_period: NotRequired[
        "capo_compute_optimizer.types.look_back_period_preference.LookBackPeriodPreference"
    ]
    """<p>The number of days for which utilization metrics were analyzed for the volume.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> EBSEffectiveRecommendationPreferences:
    out: EBSEffectiveRecommendationPreferences = {}  # type: ignore[typeddict-item]
    if data.get("savingsEstimationMode") is not None:
        import capo_compute_optimizer.types.ebs_savings_estimation_mode

        out["savings_estimation_mode"] = (
            capo_compute_optimizer.types.ebs_savings_estimation_mode._deserialize_aws_json_1_0(
                data["savingsEstimationMode"]
            )
        )
    if data.get("lookBackPeriod") is not None:
        import capo_compute_optimizer.types.look_back_period_preference

        out["look_back_period"] = (
            capo_compute_optimizer.types.look_back_period_preference._deserialize_aws_json_1_0(
                data["lookBackPeriod"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> EBSEffectiveRecommendationPreferences:
    out: EBSEffectiveRecommendationPreferences = {}  # type: ignore[typeddict-item]
    if data.get("savingsEstimationMode") is not None:
        import capo_compute_optimizer.types.ebs_savings_estimation_mode

        out["savings_estimation_mode"] = (
            capo_compute_optimizer.types.ebs_savings_estimation_mode._deserialize_cbor(
                data["savingsEstimationMode"]
            )
        )
    if data.get("lookBackPeriod") is not None:
        import capo_compute_optimizer.types.look_back_period_preference

        out["look_back_period"] = (
            capo_compute_optimizer.types.look_back_period_preference._deserialize_cbor(
                data["lookBackPeriod"]
            )
        )
    return out
