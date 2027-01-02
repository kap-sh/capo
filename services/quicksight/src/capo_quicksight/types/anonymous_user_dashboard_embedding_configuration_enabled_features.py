"""Generated from Smithy shape ``com.amazonaws.quicksight#AnonymousUserDashboardEmbeddingConfigurationEnabledFeatures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.anonymous_user_dashboard_embedding_configuration_enabled_feature

AnonymousUserDashboardEmbeddingConfigurationEnabledFeatures: TypeAlias = list[
    "capo_quicksight.types.anonymous_user_dashboard_embedding_configuration_enabled_feature.AnonymousUserDashboardEmbeddingConfigurationEnabledFeature"
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: AnonymousUserDashboardEmbeddingConfigurationEnabledFeatures,
) -> list:
    import capo_quicksight.types.anonymous_user_dashboard_embedding_configuration_enabled_feature

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.anonymous_user_dashboard_embedding_configuration_enabled_feature._serialize_json(
                item
            )
        )
    return out
