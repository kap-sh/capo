"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#InferenceExecutionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.bounded_length_string
    import capo_lookoutequipment.types.inference_execution_status
    import capo_lookoutequipment.types.inference_input_configuration
    import capo_lookoutequipment.types.inference_output_configuration
    import capo_lookoutequipment.types.inference_scheduler_arn
    import capo_lookoutequipment.types.inference_scheduler_name
    import capo_lookoutequipment.types.model_arn
    import capo_lookoutequipment.types.model_name
    import capo_lookoutequipment.types.model_version
    import capo_lookoutequipment.types.model_version_arn
    import capo_lookoutequipment.types.s3_object
    import capo_lookoutequipment.types.timestamp


class InferenceExecutionSummary(TypedDict, closed=True):
    model_name: NotRequired["capo_lookoutequipment.types.model_name.ModelName"]
    """<p>The name of the machine learning model being used for the inference execution. </p>"""
    model_arn: NotRequired["capo_lookoutequipment.types.model_arn.ModelArn"]
    """<p>The Amazon Resource Name (ARN) of the machine learning model used for the inference execution. </p>"""
    inference_scheduler_name: NotRequired[
        "capo_lookoutequipment.types.inference_scheduler_name.InferenceSchedulerName"
    ]
    """<p>The name of the inference scheduler being used for the inference execution. </p>"""
    inference_scheduler_arn: NotRequired[
        "capo_lookoutequipment.types.inference_scheduler_arn.InferenceSchedulerArn"
    ]
    """<p> The Amazon Resource Name (ARN) of the inference scheduler being used for the inference execution. </p>"""
    scheduled_start_time: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p>Indicates the start time at which the inference scheduler began the specific inference execution. </p>"""
    data_start_time: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p>Indicates the time reference in the dataset at which the inference execution began. </p>"""
    data_end_time: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p>Indicates the time reference in the dataset at which the inference execution stopped. </p>"""
    data_input_configuration: NotRequired[
        "capo_lookoutequipment.types.inference_input_configuration.InferenceInputConfiguration"
    ]
    """<p> Specifies configuration information for the input data for the inference scheduler, including delimiter, format, and dataset location. </p>"""
    data_output_configuration: NotRequired[
        "capo_lookoutequipment.types.inference_output_configuration.InferenceOutputConfiguration"
    ]
    """<p> Specifies configuration information for the output results from for the inference execution, including the output Amazon S3 location. </p>"""
    customer_result_object: NotRequired[
        "capo_lookoutequipment.types.s3_object.S3Object"
    ]
    """<p>The S3 object that the inference execution results were uploaded to.</p>"""
    status: NotRequired[
        "capo_lookoutequipment.types.inference_execution_status.InferenceExecutionStatus"
    ]
    """<p>Indicates the status of the inference execution. </p>"""
    failed_reason: NotRequired[
        "capo_lookoutequipment.types.bounded_length_string.BoundedLengthString"
    ]
    """<p> Specifies the reason for failure when an inference execution has failed. </p>"""
    model_version: NotRequired["capo_lookoutequipment.types.model_version.ModelVersion"]
    """<p>The model version used for the inference execution.</p>"""
    model_version_arn: NotRequired[
        "capo_lookoutequipment.types.model_version_arn.ModelVersionArn"
    ]
    """<p>The Amazon Resource Number (ARN) of the model version used for the inference execution.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> InferenceExecutionSummary:
    out: InferenceExecutionSummary = {}  # type: ignore[typeddict-item]
    if data.get("ModelName") is not None:
        out["model_name"] = data["ModelName"]
    if data.get("ModelArn") is not None:
        out["model_arn"] = data["ModelArn"]
    if data.get("InferenceSchedulerName") is not None:
        out["inference_scheduler_name"] = data["InferenceSchedulerName"]
    if data.get("InferenceSchedulerArn") is not None:
        out["inference_scheduler_arn"] = data["InferenceSchedulerArn"]
    if data.get("ScheduledStartTime") is not None:
        import capo_lookoutequipment.types.timestamp

        out["scheduled_start_time"] = (
            capo_lookoutequipment.types.timestamp._deserialize_aws_json_1_0(
                data["ScheduledStartTime"]
            )
        )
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
    if data.get("DataInputConfiguration") is not None:
        import capo_lookoutequipment.types.inference_input_configuration

        out["data_input_configuration"] = (
            capo_lookoutequipment.types.inference_input_configuration._deserialize_aws_json_1_0(
                data["DataInputConfiguration"]
            )
        )
    if data.get("DataOutputConfiguration") is not None:
        import capo_lookoutequipment.types.inference_output_configuration

        out["data_output_configuration"] = (
            capo_lookoutequipment.types.inference_output_configuration._deserialize_aws_json_1_0(
                data["DataOutputConfiguration"]
            )
        )
    if data.get("CustomerResultObject") is not None:
        import capo_lookoutequipment.types.s3_object

        out["customer_result_object"] = (
            capo_lookoutequipment.types.s3_object._deserialize_aws_json_1_0(
                data["CustomerResultObject"]
            )
        )
    if data.get("Status") is not None:
        import capo_lookoutequipment.types.inference_execution_status

        out["status"] = (
            capo_lookoutequipment.types.inference_execution_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    if data.get("FailedReason") is not None:
        out["failed_reason"] = data["FailedReason"]
    if data.get("ModelVersion") is not None:
        out["model_version"] = data["ModelVersion"]
    if data.get("ModelVersionArn") is not None:
        out["model_version_arn"] = data["ModelVersionArn"]
    return out
