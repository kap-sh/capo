"""Generated from Smithy shape ``com.amazonaws.guardduty#OrganizationFeatureStatisticsAdditionalConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.organization_feature_statistics_additional_configuration

OrganizationFeatureStatisticsAdditionalConfigurations: TypeAlias = list[
    "capo_guardduty.types.organization_feature_statistics_additional_configuration.OrganizationFeatureStatisticsAdditionalConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(
    data: list,
) -> OrganizationFeatureStatisticsAdditionalConfigurations:
    import capo_guardduty.types.organization_feature_statistics_additional_configuration

    out: OrganizationFeatureStatisticsAdditionalConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_guardduty.types.organization_feature_statistics_additional_configuration._deserialize_json(
                item
            )
        )
    return out
