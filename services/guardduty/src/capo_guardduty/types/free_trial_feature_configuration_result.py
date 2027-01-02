"""Generated from Smithy shape ``com.amazonaws.guardduty#FreeTrialFeatureConfigurationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.free_trial_feature_result
    import capo_guardduty.types.integer


class FreeTrialFeatureConfigurationResult(TypedDict, closed=True):
    name: NotRequired[
        "capo_guardduty.types.free_trial_feature_result.FreeTrialFeatureResult"
    ]
    """<p>The name of the feature for which the free trial is configured.</p>"""
    free_trial_days_remaining: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>The number of the remaining free trial days for the feature.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FreeTrialFeatureConfigurationResult:
    out: FreeTrialFeatureConfigurationResult = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_guardduty.types.free_trial_feature_result

        out["name"] = capo_guardduty.types.free_trial_feature_result._deserialize_json(
            data["name"]
        )
    if data.get("freeTrialDaysRemaining") is not None:
        out["free_trial_days_remaining"] = data["freeTrialDaysRemaining"]
    return out
