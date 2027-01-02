"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ReplicationTaskAssessmentRunResultStatistic``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.integer


class ReplicationTaskAssessmentRunResultStatistic(TypedDict, closed=True):
    passed: "capo_database_migration_service.types.integer.Integer"
    """<p>The number of individual assessments that successfully passed all checks in the assessment run.</p>"""
    failed: "capo_database_migration_service.types.integer.Integer"
    """<p>The number of individual assessments that failed to meet the criteria defined in the assessment run.</p>"""
    error: "capo_database_migration_service.types.integer.Integer"
    """<p>The number of individual assessments that encountered a critical error and could not complete properly.</p>"""
    warning: "capo_database_migration_service.types.integer.Integer"
    """<p>Indicates that the recent completed AssessmentRun triggered a warning.</p>"""
    cancelled: "capo_database_migration_service.types.integer.Integer"
    """<p> The number of individual assessments that were cancelled during the assessment run. </p>"""
    skipped: "capo_database_migration_service.types.integer.Integer"
    """<p>The number of individual assessments that were skipped during the assessment run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ReplicationTaskAssessmentRunResultStatistic:
    out: ReplicationTaskAssessmentRunResultStatistic = {}  # type: ignore[typeddict-item]
    if data.get("Passed") is not None:
        out["passed"] = data["Passed"]
    else:
        out["passed"] = 0
    if data.get("Failed") is not None:
        out["failed"] = data["Failed"]
    else:
        out["failed"] = 0
    if data.get("Error") is not None:
        out["error"] = data["Error"]
    else:
        out["error"] = 0
    if data.get("Warning") is not None:
        out["warning"] = data["Warning"]
    else:
        out["warning"] = 0
    if data.get("Cancelled") is not None:
        out["cancelled"] = data["Cancelled"]
    else:
        out["cancelled"] = 0
    if data.get("Skipped") is not None:
        out["skipped"] = data["Skipped"]
    else:
        out["skipped"] = 0
    return out
