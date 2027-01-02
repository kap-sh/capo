"""Generated from Smithy shape ``com.amazonaws.guardduty#OrganizationFeaturesConfigurationsResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.organization_feature_configuration_result

OrganizationFeaturesConfigurationsResults: TypeAlias = list[
    "capo_guardduty.types.organization_feature_configuration_result.OrganizationFeatureConfigurationResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OrganizationFeaturesConfigurationsResults:
    import capo_guardduty.types.organization_feature_configuration_result

    out: OrganizationFeaturesConfigurationsResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_guardduty.types.organization_feature_configuration_result._deserialize_json(
                item
            )
        )
    return out
