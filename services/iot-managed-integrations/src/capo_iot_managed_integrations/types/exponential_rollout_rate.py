"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ExponentialRolloutRate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.base_rate_per_minute
    import capo_iot_managed_integrations.types.increment_factor
    import capo_iot_managed_integrations.types.rollout_rate_increase_criteria


class ExponentialRolloutRate(TypedDict, closed=True):
    base_rate_per_minute: NotRequired[
        "capo_iot_managed_integrations.types.base_rate_per_minute.BaseRatePerMinute"
    ]
    """<p>The base rate per minute for the rollout of an over-the-air (OTA) task.</p>"""
    increment_factor: NotRequired[
        "capo_iot_managed_integrations.types.increment_factor.IncrementFactor"
    ]
    """<p>The incremental factor for increasing the rollout rate of an over-the-air (OTA) task.</p>"""
    rate_increase_criteria: NotRequired[
        "capo_iot_managed_integrations.types.rollout_rate_increase_criteria.RolloutRateIncreaseCriteria"
    ]
    """<p>The criteria for increasing the rollout rate of an over-the-air (OTA) task.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExponentialRolloutRate) -> dict:
    out: dict = {}
    if "base_rate_per_minute" in value:
        out["BaseRatePerMinute"] = value["base_rate_per_minute"]
    if "increment_factor" in value:
        out["IncrementFactor"] = (
            "NaN"
            if value["increment_factor"] != value["increment_factor"]
            else "Infinity"
            if value["increment_factor"] == float("inf")
            else "-Infinity"
            if value["increment_factor"] == float("-inf")
            else value["increment_factor"]
        )
    if "rate_increase_criteria" in value:
        import capo_iot_managed_integrations.types.rollout_rate_increase_criteria

        out["RateIncreaseCriteria"] = (
            capo_iot_managed_integrations.types.rollout_rate_increase_criteria._serialize_json(
                value["rate_increase_criteria"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ExponentialRolloutRate:
    out: ExponentialRolloutRate = {}  # type: ignore[typeddict-item]
    if data.get("BaseRatePerMinute") is not None:
        out["base_rate_per_minute"] = data["BaseRatePerMinute"]
    if data.get("IncrementFactor") is not None:
        out["increment_factor"] = float(data["IncrementFactor"])
    if data.get("RateIncreaseCriteria") is not None:
        import capo_iot_managed_integrations.types.rollout_rate_increase_criteria

        out["rate_increase_criteria"] = (
            capo_iot_managed_integrations.types.rollout_rate_increase_criteria._deserialize_json(
                data["RateIncreaseCriteria"]
            )
        )
    return out
