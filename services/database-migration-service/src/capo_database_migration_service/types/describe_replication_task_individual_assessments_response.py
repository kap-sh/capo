"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeReplicationTaskIndividualAssessmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.replication_task_individual_assessment_list
    import capo_database_migration_service.types.string


class DescribeReplicationTaskIndividualAssessmentsResponse(TypedDict, closed=True):
    marker: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>A pagination token returned for you to pass to a subsequent request. If you pass this token as the <code>Marker</code> value in a subsequent request, the response includes only records beyond the marker, up to the value specified in the request by <code>MaxRecords</code>.</p>"""
    replication_task_individual_assessments: NotRequired[
        "capo_database_migration_service.types.replication_task_individual_assessment_list.ReplicationTaskIndividualAssessmentList"
    ]
    """<p>One or more individual assessments as specified by <code>Filters</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeReplicationTaskIndividualAssessmentsResponse:
    out: DescribeReplicationTaskIndividualAssessmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("ReplicationTaskIndividualAssessments") is not None:
        import capo_database_migration_service.types.replication_task_individual_assessment_list

        out["replication_task_individual_assessments"] = (
            capo_database_migration_service.types.replication_task_individual_assessment_list._deserialize_aws_json_1_1(
                data["ReplicationTaskIndividualAssessments"]
            )
        )
    return out
