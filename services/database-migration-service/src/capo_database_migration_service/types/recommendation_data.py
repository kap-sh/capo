"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#RecommendationData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.rds_recommendation


class RecommendationData(TypedDict, closed=True):
    rds_engine: NotRequired[
        "capo_database_migration_service.types.rds_recommendation.RdsRecommendation"
    ]
    """<p>The recommendation of a target Amazon RDS database engine.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RecommendationData:
    out: RecommendationData = {}  # type: ignore[typeddict-item]
    if data.get("RdsEngine") is not None:
        import capo_database_migration_service.types.rds_recommendation

        out["rds_engine"] = (
            capo_database_migration_service.types.rds_recommendation._deserialize_aws_json_1_1(
                data["RdsEngine"]
            )
        )
    return out
