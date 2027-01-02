"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#DescribeInferenceSchedulerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.data_delay_offset_in_minutes
    import capo_lookoutequipment.types.data_upload_frequency
    import capo_lookoutequipment.types.iam_role_arn
    import capo_lookoutequipment.types.inference_input_configuration
    import capo_lookoutequipment.types.inference_output_configuration
    import capo_lookoutequipment.types.inference_scheduler_arn
    import capo_lookoutequipment.types.inference_scheduler_name
    import capo_lookoutequipment.types.inference_scheduler_status
    import capo_lookoutequipment.types.kms_key_arn
    import capo_lookoutequipment.types.latest_inference_result
    import capo_lookoutequipment.types.model_arn
    import capo_lookoutequipment.types.model_name
    import capo_lookoutequipment.types.timestamp


class DescribeInferenceSchedulerResponse(TypedDict, closed=True):
    model_arn: NotRequired["capo_lookoutequipment.types.model_arn.ModelArn"]
    """<p>The Amazon Resource Name (ARN) of the machine learning model of the inference scheduler being described. </p>"""
    model_name: NotRequired["capo_lookoutequipment.types.model_name.ModelName"]
    """<p>The name of the machine learning model of the inference scheduler being described. </p>"""
    inference_scheduler_name: NotRequired[
        "capo_lookoutequipment.types.inference_scheduler_name.InferenceSchedulerName"
    ]
    """<p>The name of the inference scheduler being described. </p>"""
    inference_scheduler_arn: NotRequired[
        "capo_lookoutequipment.types.inference_scheduler_arn.InferenceSchedulerArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the inference scheduler being described. </p>"""
    status: NotRequired[
        "capo_lookoutequipment.types.inference_scheduler_status.InferenceSchedulerStatus"
    ]
    """<p>Indicates the status of the inference scheduler. </p>"""
    data_delay_offset_in_minutes: NotRequired[
        "capo_lookoutequipment.types.data_delay_offset_in_minutes.DataDelayOffsetInMinutes"
    ]
    """<p> A period of time (in minutes) by which inference on the data is delayed after the data starts. For instance, if you select an offset delay time of five minutes, inference will not begin on the data until the first data measurement after the five minute mark. For example, if five minutes is selected, the inference scheduler will wake up at the configured frequency with the additional five minute delay time to check the customer S3 bucket. The customer can upload data at the same frequency and they don't need to stop and restart the scheduler when uploading new data.</p>"""
    data_upload_frequency: NotRequired[
        "capo_lookoutequipment.types.data_upload_frequency.DataUploadFrequency"
    ]
    """<p>Specifies how often data is uploaded to the source S3 bucket for the input data. This value is the length of time between data uploads. For instance, if you select 5 minutes, Amazon Lookout for Equipment will upload the real-time data to the source bucket once every 5 minutes. This frequency also determines how often Amazon Lookout for Equipment starts a scheduled inference on your data. In this example, it starts once every 5 minutes. </p>"""
    created_at: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p>Specifies the time at which the inference scheduler was created. </p>"""
    updated_at: NotRequired["capo_lookoutequipment.types.timestamp.Timestamp"]
    """<p>Specifies the time at which the inference scheduler was last updated, if it was. </p>"""
    data_input_configuration: NotRequired[
        "capo_lookoutequipment.types.inference_input_configuration.InferenceInputConfiguration"
    ]
    """<p> Specifies configuration information for the input data for the inference scheduler, including delimiter, format, and dataset location. </p>"""
    data_output_configuration: NotRequired[
        "capo_lookoutequipment.types.inference_output_configuration.InferenceOutputConfiguration"
    ]
    """<p> Specifies information for the output results for the inference scheduler, including the output S3 location. </p>"""
    role_arn: NotRequired["capo_lookoutequipment.types.iam_role_arn.IamRoleArn"]
    """<p> The Amazon Resource Name (ARN) of a role with permission to access the data source for the inference scheduler being described. </p>"""
    server_side_kms_key_id: NotRequired[
        "capo_lookoutequipment.types.kms_key_arn.KmsKeyArn"
    ]
    """<p>Provides the identifier of the KMS key used to encrypt inference scheduler data by Amazon Lookout for Equipment. </p>"""
    latest_inference_result: NotRequired[
        "capo_lookoutequipment.types.latest_inference_result.LatestInferenceResult"
    ]
    """<p>Indicates whether the latest execution for the inference scheduler was Anomalous (anomalous events found) or Normal (no anomalous events found).</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeInferenceSchedulerResponse:
    out: DescribeInferenceSchedulerResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelArn") is not None:
        out["model_arn"] = data["ModelArn"]
    if data.get("ModelName") is not None:
        out["model_name"] = data["ModelName"]
    if data.get("InferenceSchedulerName") is not None:
        out["inference_scheduler_name"] = data["InferenceSchedulerName"]
    if data.get("InferenceSchedulerArn") is not None:
        out["inference_scheduler_arn"] = data["InferenceSchedulerArn"]
    if data.get("Status") is not None:
        import capo_lookoutequipment.types.inference_scheduler_status

        out["status"] = (
            capo_lookoutequipment.types.inference_scheduler_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    if data.get("DataDelayOffsetInMinutes") is not None:
        out["data_delay_offset_in_minutes"] = data["DataDelayOffsetInMinutes"]
    if data.get("DataUploadFrequency") is not None:
        import capo_lookoutequipment.types.data_upload_frequency

        out["data_upload_frequency"] = (
            capo_lookoutequipment.types.data_upload_frequency._deserialize_aws_json_1_0(
                data["DataUploadFrequency"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_lookoutequipment.types.timestamp

        out["created_at"] = (
            capo_lookoutequipment.types.timestamp._deserialize_aws_json_1_0(
                data["CreatedAt"]
            )
        )
    if data.get("UpdatedAt") is not None:
        import capo_lookoutequipment.types.timestamp

        out["updated_at"] = (
            capo_lookoutequipment.types.timestamp._deserialize_aws_json_1_0(
                data["UpdatedAt"]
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
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("ServerSideKmsKeyId") is not None:
        out["server_side_kms_key_id"] = data["ServerSideKmsKeyId"]
    if data.get("LatestInferenceResult") is not None:
        import capo_lookoutequipment.types.latest_inference_result

        out["latest_inference_result"] = (
            capo_lookoutequipment.types.latest_inference_result._deserialize_aws_json_1_0(
                data["LatestInferenceResult"]
            )
        )
    return out
