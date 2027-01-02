"""Generated from Smithy shape ``com.amazonaws.machinelearning#GetDataSourceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_machine_learning.types.aws_user_arn
    import capo_machine_learning.types.compute_statistics
    import capo_machine_learning.types.data_rearrangement
    import capo_machine_learning.types.data_schema
    import capo_machine_learning.types.entity_id
    import capo_machine_learning.types.entity_name
    import capo_machine_learning.types.entity_status
    import capo_machine_learning.types.epoch_time
    import capo_machine_learning.types.long_type
    import capo_machine_learning.types.message
    import capo_machine_learning.types.presigned_s3_url
    import capo_machine_learning.types.rds_metadata
    import capo_machine_learning.types.redshift_metadata
    import capo_machine_learning.types.role_arn
    import capo_machine_learning.types.s3_url


class GetDataSourceOutput(TypedDict, closed=True):
    data_source_id: NotRequired["capo_machine_learning.types.entity_id.EntityId"]
    """<p>The ID assigned to the <code>DataSource</code> at creation. This value should be identical to the value of the <code>DataSourceId</code> in the request.</p>"""
    data_location_s3: NotRequired["capo_machine_learning.types.s3_url.S3Url"]
    """<p>The location of the data file or directory in Amazon Simple Storage Service (Amazon S3).</p>"""
    data_rearrangement: NotRequired[
        "capo_machine_learning.types.data_rearrangement.DataRearrangement"
    ]
    """<p>A JSON string that represents the splitting and rearrangement requirement used when this <code>DataSource</code> was created.</p>"""
    created_by_iam_user: NotRequired[
        "capo_machine_learning.types.aws_user_arn.AwsUserArn"
    ]
    """<p>The AWS user account from which the <code>DataSource</code> was created. The account type can be either an AWS root account or an AWS Identity and Access Management (IAM) user account.</p>"""
    created_at: NotRequired["capo_machine_learning.types.epoch_time.EpochTime"]
    """<p>The time that the <code>DataSource</code> was created. The time is expressed in epoch time.</p>"""
    last_updated_at: NotRequired["capo_machine_learning.types.epoch_time.EpochTime"]
    """<p>The time of the most recent edit to the <code>DataSource</code>. The time is expressed in epoch time.</p>"""
    data_size_in_bytes: NotRequired["capo_machine_learning.types.long_type.LongType"]
    """<p>The total size of observations in the data files.</p>"""
    number_of_files: NotRequired["capo_machine_learning.types.long_type.LongType"]
    """<p>The number of data files referenced by the <code>DataSource</code>.</p>"""
    name: NotRequired["capo_machine_learning.types.entity_name.EntityName"]
    """<p>A user-supplied name or description of the <code>DataSource</code>.</p>"""
    status: NotRequired["capo_machine_learning.types.entity_status.EntityStatus"]
    """<p>The current status of the <code>DataSource</code>. This element can have one of the following values:</p> <ul> <li> <p> <code>PENDING</code> - Amazon ML submitted a request to create a <code>DataSource</code>.</p> </li> <li> <p> <code>INPROGRESS</code> - The creation process is underway.</p> </li> <li> <p> <code>FAILED</code> - The request to create a <code>DataSource</code> did not run to completion. It is not usable.</p> </li> <li> <p> <code>COMPLETED</code> - The creation process completed successfully.</p> </li> <li> <p> <code>DELETED</code> - The <code>DataSource</code> is marked as deleted. It is not usable.</p> </li> </ul>"""
    log_uri: NotRequired["capo_machine_learning.types.presigned_s3_url.PresignedS3Url"]
    """<p>A link to the file containing logs of <code>CreateDataSourceFrom*</code> operations.</p>"""
    message: NotRequired["capo_machine_learning.types.message.Message"]
    """<p>The user-supplied description of the most recent details about creating the <code>DataSource</code>.</p>"""
    redshift_metadata: NotRequired[
        "capo_machine_learning.types.redshift_metadata.RedshiftMetadata"
    ]
    rds_metadata: NotRequired["capo_machine_learning.types.rds_metadata.RDSMetadata"]
    role_arn: NotRequired["capo_machine_learning.types.role_arn.RoleARN"]
    compute_statistics: (
        "capo_machine_learning.types.compute_statistics.ComputeStatistics"
    )
    """<p> The parameter is <code>true</code> if statistics need to be generated from the observation data. </p>"""
    compute_time: NotRequired["capo_machine_learning.types.long_type.LongType"]
    """<p>The approximate CPU time in milliseconds that Amazon Machine Learning spent processing the <code>DataSource</code>, normalized and scaled on computation resources. <code>ComputeTime</code> is only available if the <code>DataSource</code> is in the <code>COMPLETED</code> state and the <code>ComputeStatistics</code> is set to true.</p>"""
    finished_at: NotRequired["capo_machine_learning.types.epoch_time.EpochTime"]
    """<p>The epoch time when Amazon Machine Learning marked the <code>DataSource</code> as <code>COMPLETED</code> or <code>FAILED</code>. <code>FinishedAt</code> is only available when the <code>DataSource</code> is in the <code>COMPLETED</code> or <code>FAILED</code> state.</p>"""
    started_at: NotRequired["capo_machine_learning.types.epoch_time.EpochTime"]
    """<p>The epoch time when Amazon Machine Learning marked the <code>DataSource</code> as <code>INPROGRESS</code>. <code>StartedAt</code> isn't available if the <code>DataSource</code> is in the <code>PENDING</code> state.</p>"""
    data_source_schema: NotRequired[
        "capo_machine_learning.types.data_schema.DataSchema"
    ]
    """<p>The schema used by all of the data files of this <code>DataSource</code>.</p> <p> <b>Note:</b> This parameter is provided as part of the verbose format.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDataSourceOutput:
    out: GetDataSourceOutput = {}  # type: ignore[typeddict-item]
    if data.get("DataSourceId") is not None:
        out["data_source_id"] = data["DataSourceId"]
    if data.get("DataLocationS3") is not None:
        out["data_location_s3"] = data["DataLocationS3"]
    if data.get("DataRearrangement") is not None:
        out["data_rearrangement"] = data["DataRearrangement"]
    if data.get("CreatedByIamUser") is not None:
        out["created_by_iam_user"] = data["CreatedByIamUser"]
    if data.get("CreatedAt") is not None:
        import capo_machine_learning.types.epoch_time

        out["created_at"] = (
            capo_machine_learning.types.epoch_time._deserialize_aws_json_1_1(
                data["CreatedAt"]
            )
        )
    if data.get("LastUpdatedAt") is not None:
        import capo_machine_learning.types.epoch_time

        out["last_updated_at"] = (
            capo_machine_learning.types.epoch_time._deserialize_aws_json_1_1(
                data["LastUpdatedAt"]
            )
        )
    if data.get("DataSizeInBytes") is not None:
        out["data_size_in_bytes"] = data["DataSizeInBytes"]
    if data.get("NumberOfFiles") is not None:
        out["number_of_files"] = data["NumberOfFiles"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_machine_learning.types.entity_status

        out["status"] = (
            capo_machine_learning.types.entity_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("LogUri") is not None:
        out["log_uri"] = data["LogUri"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("RedshiftMetadata") is not None:
        import capo_machine_learning.types.redshift_metadata

        out["redshift_metadata"] = (
            capo_machine_learning.types.redshift_metadata._deserialize_aws_json_1_1(
                data["RedshiftMetadata"]
            )
        )
    if data.get("RDSMetadata") is not None:
        import capo_machine_learning.types.rds_metadata

        out["rds_metadata"] = (
            capo_machine_learning.types.rds_metadata._deserialize_aws_json_1_1(
                data["RDSMetadata"]
            )
        )
    if data.get("RoleARN") is not None:
        out["role_arn"] = data["RoleARN"]
    if data.get("ComputeStatistics") is not None:
        out["compute_statistics"] = data["ComputeStatistics"]
    else:
        out["compute_statistics"] = False
    if data.get("ComputeTime") is not None:
        out["compute_time"] = data["ComputeTime"]
    if data.get("FinishedAt") is not None:
        import capo_machine_learning.types.epoch_time

        out["finished_at"] = (
            capo_machine_learning.types.epoch_time._deserialize_aws_json_1_1(
                data["FinishedAt"]
            )
        )
    if data.get("StartedAt") is not None:
        import capo_machine_learning.types.epoch_time

        out["started_at"] = (
            capo_machine_learning.types.epoch_time._deserialize_aws_json_1_1(
                data["StartedAt"]
            )
        )
    if data.get("DataSourceSchema") is not None:
        out["data_source_schema"] = data["DataSourceSchema"]
    return out
