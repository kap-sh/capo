"""Generated from Smithy shape ``com.amazonaws.guardduty#FreeTrialFeatureConfigurationsResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.free_trial_feature_configuration_result

FreeTrialFeatureConfigurationsResults: TypeAlias = list[
    "capo_guardduty.types.free_trial_feature_configuration_result.FreeTrialFeatureConfigurationResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FreeTrialFeatureConfigurationsResults:
    import capo_guardduty.types.free_trial_feature_configuration_result

    out: FreeTrialFeatureConfigurationsResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_guardduty.types.free_trial_feature_configuration_result._deserialize_json(
                item
            )
        )
    return out
