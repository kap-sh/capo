"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#DescribeDatasetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.data_quality_summary
    import capo_lookoutequipment.types.dataset_arn
    import capo_lookoutequipment.types.dataset_name
    import capo_lookoutequipment.types.dataset_status
    import capo_lookoutequipment.types.iam_role_arn
    import capo_lookoutequipment.types.ingested_files_summary
    import capo_lookoutequipment.types.ingestion_input_configuration
    import capo_lookoutequipment.types.kms_key_arn
    import capo_lookoutequipment.types.synthesized_json_inline_data_schema
    import capo_lookoutequipment.types.timestamp


class DescribeDatasetResponse(TypedDict, closed=True):
    dataset_name: NotRequired["capo_lookoutequipment.types.dataset_name.DatasetName"]
    """<p>The name of the dataset being described. </p>"""
    dataset_arn: NotRequired["capo_lookoutequipment.types.dataset_arn.DatasetArn"]
    """<p>The Amazon Resource Name (ARN) of the dataset being described. </p>"""
    created_at: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p>Specifies the time the dataset was created in Lookout for Equipment. </p>"""
    last_updated_at: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p>Specifies the time the dataset was last updated, if it was. </p>"""
    status: NotRequired["capo_lookoutequipment.types.dataset_status.DatasetStatus"]
    """<p>Indicates the status of the dataset. </p>"""
    schema: NotRequired[
        "capo_lookoutequipment.types.synthesized_json_inline_data_schema.SynthesizedJsonInlineDataSchema"
    ]
    """<p>A JSON description of the data that is in each time series dataset, including names, column names, and data types. </p>"""
    server_side_kms_key_id: NotRequired[
        "capo_lookoutequipment.types.kms_key_arn.KmsKeyArn"
    ]
    """<p>Provides the identifier of the KMS key used to encrypt dataset data by Amazon Lookout for Equipment. </p>"""
    ingestion_input_configuration: NotRequired[
        "capo_lookoutequipment.types.ingestion_input_configuration.IngestionInputConfiguration"
    ]
    """<p>Specifies the S3 location configuration for the data input for the data ingestion job. </p>"""
    data_quality_summary: NotRequired[
        "capo_lookoutequipment.types.data_quality_summary.DataQualitySummary"
    ]
    """<p> Gives statistics associated with the given dataset for the latest successful associated ingestion job id. These statistics primarily relate to quantifying incorrect data such as MissingCompleteSensorData, MissingSensorData, UnsupportedDateFormats, InsufficientSensorData, and DuplicateTimeStamps. </p>"""
    ingested_files_summary: NotRequired[
        "capo_lookoutequipment.types.ingested_files_summary.IngestedFilesSummary"
    ]
    """<p>IngestedFilesSummary associated with the given dataset for the latest successful associated ingestion job id. </p>"""
    role_arn: NotRequired["capo_lookoutequipment.types.iam_role_arn.IamRoleArn"]
    """<p> The Amazon Resource Name (ARN) of the IAM role that you are using for this the data ingestion job. </p>"""
    data_start_time: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p> Indicates the earliest timestamp corresponding to data that was successfully ingested during the most recent ingestion of this particular dataset. </p>"""
    data_end_time: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p> Indicates the latest timestamp corresponding to data that was successfully ingested during the most recent ingestion of this particular dataset. </p>"""
    source_dataset_arn: NotRequired[
        "capo_lookoutequipment.types.dataset_arn.DatasetArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the source dataset from which the current data being described was imported from.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeDatasetResponse:
    out: DescribeDatasetResponse = {}  # type: ignore[typeddict-item]
    if data.get("DatasetName") is not None:
        out["dataset_name"] = data["DatasetName"]
    if data.get("DatasetArn") is not None:
        out["dataset_arn"] = data["DatasetArn"]
    if data.get("CreatedAt") is not None:
        import capo_lookoutequipment.types.timestamp

        out["created_at"] = (
            capo_lookoutequipment.types.timestamp._deserialize_aws_json_1_0(
                data["CreatedAt"]
            )
        )
    if data.get("LastUpdatedAt") is not None:
        import capo_lookoutequipment.types.timestamp

        out["last_updated_at"] = (
            capo_lookoutequipment.types.timestamp._deserialize_aws_json_1_0(
                data["LastUpdatedAt"]
            )
        )
    if data.get("Status") is not None:
        import capo_lookoutequipment.types.dataset_status

        out["status"] = (
            capo_lookoutequipment.types.dataset_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    if data.get("Schema") is not None:
        out["schema"] = data["Schema"]
    if data.get("ServerSideKmsKeyId") is not None:
        out["server_side_kms_key_id"] = data["ServerSideKmsKeyId"]
    if data.get("IngestionInputConfiguration") is not None:
        import capo_lookoutequipment.types.ingestion_input_configuration

        out["ingestion_input_configuration"] = (
            capo_lookoutequipment.types.ingestion_input_configuration._deserialize_aws_json_1_0(
                data["IngestionInputConfiguration"]
            )
        )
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
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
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
