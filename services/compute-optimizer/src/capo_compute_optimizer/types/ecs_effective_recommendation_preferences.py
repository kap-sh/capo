"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ECSEffectiveRecommendationPreferences``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.ecs_savings_estimation_mode
    import capo_compute_optimizer.types.look_back_period_preference


class ECSEffectiveRecommendationPreferences(TypedDict, closed=True):
    savings_estimation_mode: NotRequired[
        "capo_compute_optimizer.types.ecs_savings_estimation_mode.ECSSavingsEstimationMode"
    ]
    """<p> Describes the savings estimation mode preference applied for calculating savings opportunity for Amazon ECS services. </p>"""
    look_back_period: NotRequired[
        "capo_compute_optimizer.types.look_back_period_preference.LookBackPeriodPreference"
    ]
    """<p> The number of days the Amazon ECS service utilization metrics were analyzed. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ECSEffectiveRecommendationPreferences:
    out: ECSEffectiveRecommendationPreferences = {}  # type: ignore[typeddict-item]
    if data.get("savingsEstimationMode") is not None:
        import capo_compute_optimizer.types.ecs_savings_estimation_mode

        out["savings_estimation_mode"] = (
            capo_compute_optimizer.types.ecs_savings_estimation_mode._deserialize_aws_json_1_0(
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
def _deserialize_cbor(data: dict) -> ECSEffectiveRecommendationPreferences:
    out: ECSEffectiveRecommendationPreferences = {}  # type: ignore[typeddict-item]
    if data.get("savingsEstimationMode") is not None:
        import capo_compute_optimizer.types.ecs_savings_estimation_mode

        out["savings_estimation_mode"] = (
            capo_compute_optimizer.types.ecs_savings_estimation_mode._deserialize_cbor(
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
