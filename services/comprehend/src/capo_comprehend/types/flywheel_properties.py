"""Generated from Smithy shape ``com.amazonaws.comprehend#FlywheelProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.any_length_string
    import capo_comprehend.types.comprehend_flywheel_arn
    import capo_comprehend.types.comprehend_model_arn
    import capo_comprehend.types.data_security_config
    import capo_comprehend.types.flywheel_iteration_id
    import capo_comprehend.types.flywheel_status
    import capo_comprehend.types.iam_role_arn
    import capo_comprehend.types.model_type
    import capo_comprehend.types.s3_uri
    import capo_comprehend.types.task_config
    import capo_comprehend.types.timestamp


class FlywheelProperties(TypedDict, closed=True):
    flywheel_arn: NotRequired[
        "capo_comprehend.types.comprehend_flywheel_arn.ComprehendFlywheelArn"
    ]
    """<p>The Amazon Resource Number (ARN) of the flywheel.</p>"""
    active_model_arn: NotRequired[
        "capo_comprehend.types.comprehend_model_arn.ComprehendModelArn"
    ]
    """<p>The Amazon Resource Number (ARN) of the active model version.</p>"""
    data_access_role_arn: NotRequired["capo_comprehend.types.iam_role_arn.IamRoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role that grants Amazon Comprehend permission to access the flywheel data.</p>"""
    task_config: NotRequired["capo_comprehend.types.task_config.TaskConfig"]
    """<p>Configuration about the model associated with a flywheel.</p>"""
    data_lake_s3_uri: NotRequired["capo_comprehend.types.s3_uri.S3Uri"]
    """<p>Amazon S3 URI of the data lake location. </p>"""
    data_security_config: NotRequired[
        "capo_comprehend.types.data_security_config.DataSecurityConfig"
    ]
    """<p>Data security configuration.</p>"""
    status: NotRequired["capo_comprehend.types.flywheel_status.FlywheelStatus"]
    """<p>The status of the flywheel.</p>"""
    model_type: NotRequired["capo_comprehend.types.model_type.ModelType"]
    """<p>Model type of the flywheel's model.</p>"""
    message: NotRequired["capo_comprehend.types.any_length_string.AnyLengthString"]
    """<p>A description of the status of the flywheel.</p>"""
    creation_time: NotRequired["capo_comprehend.types.timestamp.Timestamp"]
    """<p>Creation time of the flywheel.</p>"""
    last_modified_time: NotRequired["capo_comprehend.types.timestamp.Timestamp"]
    """<p>Last modified time for the flywheel.</p>"""
    latest_flywheel_iteration: NotRequired[
        "capo_comprehend.types.flywheel_iteration_id.FlywheelIterationId"
    ]
    """<p>The most recent flywheel iteration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FlywheelProperties:
    out: FlywheelProperties = {}  # type: ignore[typeddict-item]
    if data.get("FlywheelArn") is not None:
        out["flywheel_arn"] = data["FlywheelArn"]
    if data.get("ActiveModelArn") is not None:
        out["active_model_arn"] = data["ActiveModelArn"]
    if data.get("DataAccessRoleArn") is not None:
        out["data_access_role_arn"] = data["DataAccessRoleArn"]
    if data.get("TaskConfig") is not None:
        import capo_comprehend.types.task_config

        out["task_config"] = (
            capo_comprehend.types.task_config._deserialize_aws_json_1_1(
                data["TaskConfig"]
            )
        )
    if data.get("DataLakeS3Uri") is not None:
        out["data_lake_s3_uri"] = data["DataLakeS3Uri"]
    if data.get("DataSecurityConfig") is not None:
        import capo_comprehend.types.data_security_config

        out["data_security_config"] = (
            capo_comprehend.types.data_security_config._deserialize_aws_json_1_1(
                data["DataSecurityConfig"]
            )
        )
    if data.get("Status") is not None:
        import capo_comprehend.types.flywheel_status

        out["status"] = capo_comprehend.types.flywheel_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("ModelType") is not None:
        import capo_comprehend.types.model_type

        out["model_type"] = capo_comprehend.types.model_type._deserialize_aws_json_1_1(
            data["ModelType"]
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("CreationTime") is not None:
        import capo_comprehend.types.timestamp

        out["creation_time"] = (
            capo_comprehend.types.timestamp._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_comprehend.types.timestamp

        out["last_modified_time"] = (
            capo_comprehend.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("LatestFlywheelIteration") is not None:
        out["latest_flywheel_iteration"] = data["LatestFlywheelIteration"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> FlywheelProperties:
    out: FlywheelProperties = {}  # type: ignore[typeddict-item]
    if data.get("FlywheelArn") is not None:
        out["flywheel_arn"] = data["FlywheelArn"]
    if data.get("ActiveModelArn") is not None:
        out["active_model_arn"] = data["ActiveModelArn"]
    if data.get("DataAccessRoleArn") is not None:
        out["data_access_role_arn"] = data["DataAccessRoleArn"]
    if data.get("TaskConfig") is not None:
        import capo_comprehend.types.task_config

        out["task_config"] = capo_comprehend.types.task_config._deserialize_cbor(
            data["TaskConfig"]
        )
    if data.get("DataLakeS3Uri") is not None:
        out["data_lake_s3_uri"] = data["DataLakeS3Uri"]
    if data.get("DataSecurityConfig") is not None:
        import capo_comprehend.types.data_security_config

        out["data_security_config"] = (
            capo_comprehend.types.data_security_config._deserialize_cbor(
                data["DataSecurityConfig"]
            )
        )
    if data.get("Status") is not None:
        import capo_comprehend.types.flywheel_status

        out["status"] = capo_comprehend.types.flywheel_status._deserialize_cbor(
            data["Status"]
        )
    if data.get("ModelType") is not None:
        import capo_comprehend.types.model_type

        out["model_type"] = capo_comprehend.types.model_type._deserialize_cbor(
            data["ModelType"]
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("CreationTime") is not None:
        import capo_comprehend.types.timestamp

        out["creation_time"] = capo_comprehend.types.timestamp._deserialize_cbor(
            data["CreationTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_comprehend.types.timestamp

        out["last_modified_time"] = capo_comprehend.types.timestamp._deserialize_cbor(
            data["LastModifiedTime"]
        )
    if data.get("LatestFlywheelIteration") is not None:
        out["latest_flywheel_iteration"] = data["LatestFlywheelIteration"]
    return out
