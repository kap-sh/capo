"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ReplicationTaskAssessmentRunProgress``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.integer


class ReplicationTaskAssessmentRunProgress(TypedDict, closed=True):
    individual_assessment_count: "capo_database_migration_service.types.integer.Integer"
    """<p>The number of individual assessments that are specified to run.</p>"""
    individual_assessment_completed_count: (
        "capo_database_migration_service.types.integer.Integer"
    )
    """<p>The number of individual assessments that have completed, successfully or not.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReplicationTaskAssessmentRunProgress:
    out: ReplicationTaskAssessmentRunProgress = {}  # type: ignore[typeddict-item]
    if data.get("IndividualAssessmentCount") is not None:
        out["individual_assessment_count"] = data["IndividualAssessmentCount"]
    else:
        out["individual_assessment_count"] = 0
    if data.get("IndividualAssessmentCompletedCount") is not None:
        out["individual_assessment_completed_count"] = data[
            "IndividualAssessmentCompletedCount"
        ]
    else:
        out["individual_assessment_completed_count"] = 0
    return out
