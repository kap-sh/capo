"""Generated from Smithy shape ``com.amazonaws.guardduty#OrganizationFeatureStatisticsResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.organization_feature_statistics

OrganizationFeatureStatisticsResults: TypeAlias = list[
    "capo_guardduty.types.organization_feature_statistics.OrganizationFeatureStatistics"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OrganizationFeatureStatisticsResults:
    import capo_guardduty.types.organization_feature_statistics

    out: OrganizationFeatureStatisticsResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_guardduty.types.organization_feature_statistics._deserialize_json(item)
        )
    return out
