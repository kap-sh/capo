"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#DescribeDataIngestionJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.bounded_length_string
    import capo_lookoutequipment.types.data_quality_summary
    import capo_lookoutequipment.types.data_size_in_bytes
    import capo_lookoutequipment.types.dataset_arn
    import capo_lookoutequipment.types.iam_role_arn
    import capo_lookoutequipment.types.ingested_files_summary
    import capo_lookoutequipment.types.ingestion_input_configuration
    import capo_lookoutequipment.types.ingestion_job_id
    import capo_lookoutequipment.types.ingestion_job_status
    import capo_lookoutequipment.types.timestamp


class DescribeDataIngestionJobResponse(TypedDict, closed=True):
    job_id: NotRequired["capo_lookoutequipment.types.ingestion_job_id.IngestionJobId"]
    """<p>Indicates the job ID of the data ingestion job. </p>"""
    dataset_arn: NotRequired["capo_lookoutequipment.types.dataset_arn.DatasetArn"]
    """<p>The Amazon Resource Name (ARN) of the dataset being used in the data ingestion job. </p>"""
    ingestion_input_configuration: NotRequired[
        "capo_lookoutequipment.types.ingestion_input_configuration.IngestionInputConfiguration"
    ]
    """<p>Specifies the S3 location configuration for the data input for the data ingestion job. </p>"""
    role_arn: NotRequired["capo_lookoutequipment.types.iam_role_arn.IamRoleArn"]
    """<p>The Amazon Resource Name (ARN) of an IAM role with permission to access the data source being ingested. </p>"""
    created_at: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p>The time at which the data ingestion job was created. </p>"""
    status: NotRequired[
        "capo_lookoutequipment.types.ingestion_job_status.IngestionJobStatus"
    ]
    """<p>Indicates the status of the <code>DataIngestionJob</code> operation. </p>"""
    failed_reason: NotRequired[
        "capo_lookoutequipment.types.bounded_length_string.BoundedLengthString"
    ]
    """<p>Specifies the reason for failure when a data ingestion job has failed. </p>"""
    data_quality_summary: NotRequired[
        "capo_lookoutequipment.types.data_quality_summary.DataQualitySummary"
    ]
    """<p> Gives statistics about a completed ingestion job. These statistics primarily relate to quantifying incorrect data such as MissingCompleteSensorData, MissingSensorData, UnsupportedDateFormats, InsufficientSensorData, and DuplicateTimeStamps. </p>"""
    ingested_files_summary: NotRequired[
        "capo_lookoutequipment.types.ingested_files_summary.IngestedFilesSummary"
    ]
    status_detail: NotRequired[
        "capo_lookoutequipment.types.bounded_length_string.BoundedLengthString"
    ]
    """<p> Provides details about status of the ingestion job that is currently in progress. </p>"""
    ingested_data_size: NotRequired[
        "capo_lookoutequipment.types.data_size_in_bytes.DataSizeInBytes"
    ]
    """<p> Indicates the size of the ingested dataset. </p>"""
    data_start_time: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p> Indicates the earliest timestamp corresponding to data that was successfully ingested during this specific ingestion job. </p>"""
    data_end_time: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p> Indicates the latest timestamp corresponding to data that was successfully ingested during this specific ingestion job. </p>"""
    source_dataset_arn: NotRequired[
        "capo_lookoutequipment.types.dataset_arn.DatasetArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the source dataset from which the data used for the data ingestion job was imported from.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeDataIngestionJobResponse:
    out: DescribeDataIngestionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    if data.get("DatasetArn") is not None:
        out["dataset_arn"] = data["DatasetArn"]
    if data.get("IngestionInputConfiguration") is not None:
        import capo_lookoutequipment.types.ingestion_input_configuration

        out["ingestion_input_configuration"] = (
            capo_lookoutequipment.types.ingestion_input_configuration._deserialize_aws_json_1_0(
                data["IngestionInputConfiguration"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("CreatedAt") is not None:
        import capo_lookoutequipment.types.timestamp

        out["created_at"] = (
            capo_lookoutequipment.types.timestamp._deserialize_aws_json_1_0(
                data["CreatedAt"]
            )
        )
    if data.get("Status") is not None:
        import capo_lookoutequipment.types.ingestion_job_status

        out["status"] = (
            capo_lookoutequipment.types.ingestion_job_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    if data.get("FailedReason") is not None:
        out["failed_reason"] = data["FailedReason"]
    if data.get("DataQualitySummary") is not None:
        import capo_lookoutequipment.types.data_quality_summary

        out["data_quality_summary"] = (
            capo_lookoutequipment.types.data_quality_summary._deserialize_aws_json_1_0(
                data["DataQualitySummary"]
            )
        )
    if data.get("IngestedFilesSummary") is not None:
        import capo_lookoutequipment.types.ingested_files_summary

        out["ingested_files_summary"] = (
            capo_lookoutequipment.types.ingested_files_summary._deserialize_aws_json_1_0(
                data["IngestedFilesSummary"]
            )
        )
    if data.get("StatusDetail") is not None:
        out["status_detail"] = data["StatusDetail"]
    if data.get("IngestedDataSize") is not None:
        out["ingested_data_size"] = data["IngestedDataSize"]
    if data.get("DataStartTime") is not None:
        import capo_lookoutequipment.types.timestamp

        out["data_start_time"] = (
            capo_lookoutequipment.types.timestamp._deserialize_aws_json_1_0(
                data["DataStartTime"]
            )
        )
    if data.get("DataEndTime") is not None:
        import capo_lookoutequipment.types.timestamp

        out["data_end_time"] = (
            capo_lookoutequipment.types.timestamp._deserialize_aws_json_1_0(
                data["DataEndTime"]
            )
        )
    if data.get("SourceDatasetArn") is not None:
        out["source_dataset_arn"] = data["SourceDatasetArn"]
    return out
