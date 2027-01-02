"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ReplicationTaskAssessmentResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.secret_string
    import capo_database_migration_service.types.string
    import capo_database_migration_service.types.t_stamp


class ReplicationTaskAssessmentResult(TypedDict, closed=True):
    replication_task_identifier: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p> The replication task identifier of the task on which the task assessment was run. </p>"""
    replication_task_arn: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) of the replication task. </p>"""
    replication_task_last_assessment_date: NotRequired[
        "capo_database_migration_service.types.t_stamp.TStamp"
    ]
    """<p>The date the task assessment was completed. </p>"""
    assessment_status: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p> The status of the task assessment. </p>"""
    assessment_results_file: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p> The file containing the results of the task assessment. </p>"""
    assessment_results: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p> The task assessment results in JSON format. </p> <p>The response object only contains this field if you provide <a>DescribeReplicationTaskAssessmentResultsMessage$ReplicationTaskArn</a> in the request.</p>"""
    s3_object_url: NotRequired[
        "capo_database_migration_service.types.secret_string.SecretString"
    ]
    """<p> The URL of the S3 object containing the task assessment results. </p> <p>The response object only contains this field if you provide <a>DescribeReplicationTaskAssessmentResultsMessage$ReplicationTaskArn</a> in the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReplicationTaskAssessmentResult:
    out: ReplicationTaskAssessmentResult = {}  # type: ignore[typeddict-item]
    if data.get("ReplicationTaskIdentifier") is not None:
        out["replication_task_identifier"] = data["ReplicationTaskIdentifier"]
    if data.get("ReplicationTaskArn") is not None:
        out["replication_task_arn"] = data["ReplicationTaskArn"]
    if data.get("ReplicationTaskLastAssessmentDate") is not None:
        import capo_database_migration_service.types.t_stamp

        out["replication_task_last_assessment_date"] = (
            capo_database_migration_service.types.t_stamp._deserialize_aws_json_1_1(
                data["ReplicationTaskLastAssessmentDate"]
            )
        )
    if data.get("AssessmentStatus") is not None:
        out["assessment_status"] = data["AssessmentStatus"]
    if data.get("AssessmentResultsFile") is not None:
        out["assessment_results_file"] = data["AssessmentResultsFile"]
    if data.get("AssessmentResults") is not None:
        out["assessment_results"] = data["AssessmentResults"]
    if data.get("S3ObjectUrl") is not None:
        out["s3_object_url"] = data["S3ObjectUrl"]
    return out


def _redact_sensitive(value: ReplicationTaskAssessmentResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "s3_object_url" in value:
        out["s3_object_url"] = "*** Sensitive Data Redacted ***"
    return out
