"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#GetImportFileTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.import_file_task_status
    import capo_migrationhubstrategy.types.import_s3_bucket
    import capo_migrationhubstrategy.types.import_s3_key
    import capo_migrationhubstrategy.types.integer
    import capo_migrationhubstrategy.types.string
    import capo_migrationhubstrategy.types.time_stamp


class GetImportFileTaskResponse(TypedDict, closed=True):
    id: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """<p> The import file task <code>id</code> returned in the response of <a>StartImportFileTask</a>. </p>"""
    status: NotRequired[
        "capo_migrationhubstrategy.types.import_file_task_status.ImportFileTaskStatus"
    ]
    """<p> Status of import file task. </p>"""
    start_time: NotRequired["capo_migrationhubstrategy.types.time_stamp.TimeStamp"]
    """<p> Start time of the import task. </p>"""
    input_s3_bucket: NotRequired[
        "capo_migrationhubstrategy.types.import_s3_bucket.importS3Bucket"
    ]
    """<p> The S3 bucket where import file is located. </p>"""
    input_s3_key: NotRequired[
        "capo_migrationhubstrategy.types.import_s3_key.importS3Key"
    ]
    """<p> The Amazon S3 key name of the import file. </p>"""
    status_report_s3_bucket: NotRequired[
        "capo_migrationhubstrategy.types.import_s3_bucket.importS3Bucket"
    ]
    """<p> The S3 bucket name for status report of import task. </p>"""
    status_report_s3_key: NotRequired[
        "capo_migrationhubstrategy.types.import_s3_key.importS3Key"
    ]
    """<p> The Amazon S3 key name for status report of import task. The report contains details about whether each record imported successfully or why it did not.</p>"""
    completion_time: NotRequired["capo_migrationhubstrategy.types.time_stamp.TimeStamp"]
    """<p> The time that the import task completed. </p>"""
    number_of_records_success: NotRequired[
        "capo_migrationhubstrategy.types.integer.Integer"
    ]
    """<p> The number of records successfully imported. </p>"""
    number_of_records_failed: NotRequired[
        "capo_migrationhubstrategy.types.integer.Integer"
    ]
    """<p> The number of records that failed to be imported. </p>"""
    import_name: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """<p> The name of the import task given in <a>StartImportFileTask</a>. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetImportFileTaskResponse:
    out: GetImportFileTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("startTime") is not None:
        import capo_migrationhubstrategy.types.time_stamp

        out["start_time"] = (
            capo_migrationhubstrategy.types.time_stamp._deserialize_json(
                data["startTime"]
            )
        )
    if data.get("inputS3Bucket") is not None:
        out["input_s3_bucket"] = data["inputS3Bucket"]
    if data.get("inputS3Key") is not None:
        out["input_s3_key"] = data["inputS3Key"]
    if data.get("statusReportS3Bucket") is not None:
        out["status_report_s3_bucket"] = data["statusReportS3Bucket"]
    if data.get("statusReportS3Key") is not None:
        out["status_report_s3_key"] = data["statusReportS3Key"]
    if data.get("completionTime") is not None:
        import capo_migrationhubstrategy.types.time_stamp

        out["completion_time"] = (
            capo_migrationhubstrategy.types.time_stamp._deserialize_json(
                data["completionTime"]
            )
        )
    if data.get("numberOfRecordsSuccess") is not None:
        out["number_of_records_success"] = data["numberOfRecordsSuccess"]
    if data.get("numberOfRecordsFailed") is not None:
        out["number_of_records_failed"] = data["numberOfRecordsFailed"]
    if data.get("importName") is not None:
        out["import_name"] = data["importName"]
    return out
