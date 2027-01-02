"""Generated from Smithy shape ``com.amazonaws.guardduty#MemberFeaturesConfigurationsResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.member_features_configuration_result

MemberFeaturesConfigurationsResults: TypeAlias = list[
    "capo_guardduty.types.member_features_configuration_result.MemberFeaturesConfigurationResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MemberFeaturesConfigurationsResults:
    import capo_guardduty.types.member_features_configuration_result

    out: MemberFeaturesConfigurationsResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_guardduty.types.member_features_configuration_result._deserialize_json(
                item
            )
        )
    return out
