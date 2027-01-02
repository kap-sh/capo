"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeReplicationTaskAssessmentRunsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.replication_task_assessment_run_list
    import capo_database_migration_service.types.string


class DescribeReplicationTaskAssessmentRunsResponse(TypedDict, closed=True):
    marker: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>A pagination token returned for you to pass to a subsequent request. If you pass this token as the <code>Marker</code> value in a subsequent request, the response includes only records beyond the marker, up to the value specified in the request by <code>MaxRecords</code>.</p>"""
    replication_task_assessment_runs: NotRequired[
        "capo_database_migration_service.types.replication_task_assessment_run_list.ReplicationTaskAssessmentRunList"
    ]
    """<p>One or more premigration assessment runs as specified by <code>Filters</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeReplicationTaskAssessmentRunsResponse:
    out: DescribeReplicationTaskAssessmentRunsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("ReplicationTaskAssessmentRuns") is not None:
        import capo_database_migration_service.types.replication_task_assessment_run_list

        out["replication_task_assessment_runs"] = (
            capo_database_migration_service.types.replication_task_assessment_run_list._deserialize_aws_json_1_1(
                data["ReplicationTaskAssessmentRuns"]
            )
        )
    return out
