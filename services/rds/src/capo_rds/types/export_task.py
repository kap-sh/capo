"""Generated from Smithy shape ``com.amazonaws.rds#ExportTask``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.export_source_type
    import capo_rds.types.integer
    import capo_rds.types.string
    import capo_rds.types.string_list
    import capo_rds.types.t_stamp


class ExportTask(TypedDict, closed=True):
    export_task_identifier: NotRequired["capo_rds.types.string.String"]
    """<p>A unique identifier for the snapshot or cluster export task. This ID isn't an identifier for the Amazon S3 bucket where the data is exported.</p>"""
    source_arn: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the snapshot or cluster exported to Amazon S3.</p>"""
    export_only: NotRequired["capo_rds.types.string_list.StringList"]
    """<p>The data exported from the snapshot or cluster.</p> <p>Valid Values:</p> <ul> <li> <p> <code>database</code> - Export all the data from a specified database.</p> </li> <li> <p> <code>database.table</code> <i>table-name</i> - Export a table of the snapshot or cluster. This format is valid only for RDS for MySQL, RDS for MariaDB, and Aurora MySQL.</p> </li> <li> <p> <code>database.schema</code> <i>schema-name</i> - Export a database schema of the snapshot or cluster. This format is valid only for RDS for PostgreSQL and Aurora PostgreSQL.</p> </li> <li> <p> <code>database.schema.table</code> <i>table-name</i> - Export a table of the database schema. This format is valid only for RDS for PostgreSQL and Aurora PostgreSQL.</p> </li> </ul>"""
    snapshot_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The time when the snapshot was created.</p>"""
    task_start_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The time when the snapshot or cluster export task started.</p>"""
    task_end_time: NotRequired["capo_rds.types.t_stamp.TStamp"]
    """<p>The time when the snapshot or cluster export task ended.</p>"""
    s3_bucket: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon S3 bucket where the snapshot or cluster is exported to.</p>"""
    s3_prefix: NotRequired["capo_rds.types.string.String"]
    """<p>The Amazon S3 bucket prefix that is the file name and path of the exported data.</p>"""
    iam_role_arn: NotRequired["capo_rds.types.string.String"]
    """<p>The name of the IAM role that is used to write to Amazon S3 when exporting a snapshot or cluster.</p>"""
    kms_key_id: NotRequired["capo_rds.types.string.String"]
    """<p>The key identifier of the Amazon Web Services KMS key that is used to encrypt the data when it's exported to Amazon S3. The KMS key identifier is its key ARN, key ID, alias ARN, or alias name. The IAM role used for the export must have encryption and decryption permissions to use this KMS key.</p>"""
    status: NotRequired["capo_rds.types.string.String"]
    """<p>The progress status of the export task. The status can be one of the following:</p> <ul> <li> <p> <code>CANCELED</code> </p> </li> <li> <p> <code>CANCELING</code> </p> </li> <li> <p> <code>COMPLETE</code> </p> </li> <li> <p> <code>FAILED</code> </p> </li> <li> <p> <code>IN_PROGRESS</code> </p> </li> <li> <p> <code>STARTING</code> </p> </li> </ul>"""
    percent_progress: NotRequired["capo_rds.types.integer.Integer"]
    """<p>The progress of the snapshot or cluster export task as a percentage.</p>"""
    total_extracted_data_in_gb: NotRequired["capo_rds.types.integer.Integer"]
    """<p>The total amount of data exported, in gigabytes.</p>"""
    failure_cause: NotRequired["capo_rds.types.string.String"]
    """<p>The reason the export failed, if it failed.</p>"""
    warning_message: NotRequired["capo_rds.types.string.String"]
    """<p>A warning about the snapshot or cluster export task.</p>"""
    source_type: NotRequired["capo_rds.types.export_source_type.ExportSourceType"]
    """<p>The type of source for the export.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ExportTask:
    out: ExportTask = {}  # type: ignore[typeddict-item]
    child_export_task_identifier = el.find("ExportTaskIdentifier")
    if child_export_task_identifier is not None:
        out["export_task_identifier"] = str(child_export_task_identifier.text or "")
    child_source_arn = el.find("SourceArn")
    if child_source_arn is not None:
        out["source_arn"] = str(child_source_arn.text or "")
    child_export_only = el.find("ExportOnly")
    if child_export_only is not None:
        import capo_rds.types.string_list

        out["export_only"] = capo_rds.types.string_list._deserialize_query(
            child_export_only
        )
    child_snapshot_time = el.find("SnapshotTime")
    if child_snapshot_time is not None:
        import capo_rds.types.t_stamp

        out["snapshot_time"] = capo_rds.types.t_stamp._deserialize_query(
            child_snapshot_time
        )
    child_task_start_time = el.find("TaskStartTime")
    if child_task_start_time is not None:
        import capo_rds.types.t_stamp

        out["task_start_time"] = capo_rds.types.t_stamp._deserialize_query(
            child_task_start_time
        )
    child_task_end_time = el.find("TaskEndTime")
    if child_task_end_time is not None:
        import capo_rds.types.t_stamp

        out["task_end_time"] = capo_rds.types.t_stamp._deserialize_query(
            child_task_end_time
        )
    child_s3_bucket = el.find("S3Bucket")
    if child_s3_bucket is not None:
        out["s3_bucket"] = str(child_s3_bucket.text or "")
    child_s3_prefix = el.find("S3Prefix")
    if child_s3_prefix is not None:
        out["s3_prefix"] = str(child_s3_prefix.text or "")
    child_iam_role_arn = el.find("IamRoleArn")
    if child_iam_role_arn is not None:
        out["iam_role_arn"] = str(child_iam_role_arn.text or "")
    child_kms_key_id = el.find("KmsKeyId")
    if child_kms_key_id is not None:
        out["kms_key_id"] = str(child_kms_key_id.text or "")
    child_status = el.find("Status")
    if child_status is not None:
        out["status"] = str(child_status.text or "")
    child_percent_progress = el.find("PercentProgress")
    if child_percent_progress is not None:
        out["percent_progress"] = int(child_percent_progress.text or "")
    child_total_extracted_data_in_gb = el.find("TotalExtractedDataInGB")
    if child_total_extracted_data_in_gb is not None:
        out["total_extracted_data_in_gb"] = int(
            child_total_extracted_data_in_gb.text or ""
        )
    child_failure_cause = el.find("FailureCause")
    if child_failure_cause is not None:
        out["failure_cause"] = str(child_failure_cause.text or "")
    child_warning_message = el.find("WarningMessage")
    if child_warning_message is not None:
        out["warning_message"] = str(child_warning_message.text or "")
    child_source_type = el.find("SourceType")
    if child_source_type is not None:
        import capo_rds.types.export_source_type

        out["source_type"] = capo_rds.types.export_source_type._deserialize_query(
            child_source_type
        )
    return out
