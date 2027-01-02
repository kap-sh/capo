"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#RecommendationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.recommendation

RecommendationList: TypeAlias = list[
    "capo_database_migration_service.types.recommendation.Recommendation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RecommendationList:
    import capo_database_migration_service.types.recommendation

    out: RecommendationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.recommendation._deserialize_aws_json_1_1(
                item
            )
        )
    return out
