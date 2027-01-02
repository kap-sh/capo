"""Generated from Smithy shape ``com.amazonaws.frauddetector#BatchPrediction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.async_job_status
    import capo_frauddetector.types.float_version_string
    import capo_frauddetector.types.fraud_detector_arn
    import capo_frauddetector.types.iam_role_arn
    import capo_frauddetector.types.identifier
    import capo_frauddetector.types.integer
    import capo_frauddetector.types.s3_bucket_location
    import capo_frauddetector.types.string
    import capo_frauddetector.types.time


class BatchPrediction(TypedDict, closed=True):
    job_id: NotRequired["capo_frauddetector.types.identifier.identifier"]
    """<p>The job ID for the batch prediction.</p>"""
    status: NotRequired["capo_frauddetector.types.async_job_status.AsyncJobStatus"]
    """<p>The batch prediction status.</p>"""
    failure_reason: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The reason a batch prediction job failed.</p>"""
    start_time: NotRequired["capo_frauddetector.types.time.time"]
    """<p>Timestamp of when the batch prediction job started.</p>"""
    completion_time: NotRequired["capo_frauddetector.types.time.time"]
    """<p>Timestamp of when the batch prediction job completed.</p>"""
    last_heartbeat_time: NotRequired["capo_frauddetector.types.time.time"]
    """<p>Timestamp of most recent heartbeat indicating the batch prediction job was making progress.</p>"""
    input_path: NotRequired[
        "capo_frauddetector.types.s3_bucket_location.s3BucketLocation"
    ]
    """<p>The Amazon S3 location of your training file.</p>"""
    output_path: NotRequired[
        "capo_frauddetector.types.s3_bucket_location.s3BucketLocation"
    ]
    """<p>The Amazon S3 location of your output file.</p>"""
    event_type_name: NotRequired["capo_frauddetector.types.identifier.identifier"]
    """<p>The name of the event type.</p>"""
    detector_name: NotRequired["capo_frauddetector.types.identifier.identifier"]
    """<p>The name of the detector.</p>"""
    detector_version: NotRequired[
        "capo_frauddetector.types.float_version_string.floatVersionString"
    ]
    """<p>The detector version. </p>"""
    iam_role_arn: NotRequired["capo_frauddetector.types.iam_role_arn.iamRoleArn"]
    """<p>The ARN of the IAM role to use for this job request.</p>"""
    arn: NotRequired["capo_frauddetector.types.fraud_detector_arn.fraudDetectorArn"]
    """<p>The ARN of batch prediction job.</p>"""
    processed_records_count: NotRequired["capo_frauddetector.types.integer.Integer"]
    """<p>The number of records processed by the batch prediction job.</p>"""
    total_records_count: NotRequired["capo_frauddetector.types.integer.Integer"]
    """<p>The total number of records in the batch prediction job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchPrediction:
    out: BatchPrediction = {}  # type: ignore[typeddict-item]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    if data.get("status") is not None:
        import capo_frauddetector.types.async_job_status

        out["status"] = (
            capo_frauddetector.types.async_job_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("failureReason") is not None:
        out["failure_reason"] = data["failureReason"]
    if data.get("startTime") is not None:
        out["start_time"] = data["startTime"]
    if data.get("completionTime") is not None:
        out["completion_time"] = data["completionTime"]
    if data.get("lastHeartbeatTime") is not None:
        out["last_heartbeat_time"] = data["lastHeartbeatTime"]
    if data.get("inputPath") is not None:
        out["input_path"] = data["inputPath"]
    if data.get("outputPath") is not None:
        out["output_path"] = data["outputPath"]
    if data.get("eventTypeName") is not None:
        out["event_type_name"] = data["eventTypeName"]
    if data.get("detectorName") is not None:
        out["detector_name"] = data["detectorName"]
    if data.get("detectorVersion") is not None:
        out["detector_version"] = data["detectorVersion"]
    if data.get("iamRoleArn") is not None:
        out["iam_role_arn"] = data["iamRoleArn"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("processedRecordsCount") is not None:
        out["processed_records_count"] = data["processedRecordsCount"]
    if data.get("totalRecordsCount") is not None:
        out["total_records_count"] = data["totalRecordsCount"]
    return out
