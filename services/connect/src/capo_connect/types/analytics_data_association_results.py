"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDataAssociationResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.analytics_data_association_result

AnalyticsDataAssociationResults: TypeAlias = list[
    "capo_connect.types.analytics_data_association_result.AnalyticsDataAssociationResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalyticsDataAssociationResults:
    import capo_connect.types.analytics_data_association_result

    out: AnalyticsDataAssociationResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.analytics_data_association_result._deserialize_json(item)
        )
    return out
