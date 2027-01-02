"""Generated from Smithy shape ``com.amazonaws.rekognition#DescribeStreamProcessorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.date_time
    import capo_rekognition.types.kms_key_id
    import capo_rekognition.types.regions_of_interest
    import capo_rekognition.types.role_arn
    import capo_rekognition.types.stream_processor_arn
    import capo_rekognition.types.stream_processor_data_sharing_preference
    import capo_rekognition.types.stream_processor_input
    import capo_rekognition.types.stream_processor_name
    import capo_rekognition.types.stream_processor_notification_channel
    import capo_rekognition.types.stream_processor_output
    import capo_rekognition.types.stream_processor_settings
    import capo_rekognition.types.stream_processor_status
    import capo_rekognition.types.string


class DescribeStreamProcessorResponse(TypedDict, closed=True):
    name: NotRequired[
        "capo_rekognition.types.stream_processor_name.StreamProcessorName"
    ]
    """<p>Name of the stream processor. </p>"""
    stream_processor_arn: NotRequired[
        "capo_rekognition.types.stream_processor_arn.StreamProcessorArn"
    ]
    """<p>ARN of the stream processor.</p>"""
    status: NotRequired[
        "capo_rekognition.types.stream_processor_status.StreamProcessorStatus"
    ]
    """<p>Current status of the stream processor.</p>"""
    status_message: NotRequired["capo_rekognition.types.string.String"]
    """<p>Detailed status message about the stream processor.</p>"""
    creation_timestamp: NotRequired["capo_rekognition.types.date_time.DateTime"]
    """<p>Date and time the stream processor was created</p>"""
    last_update_timestamp: NotRequired["capo_rekognition.types.date_time.DateTime"]
    """<p>The time, in Unix format, the stream processor was last updated. For example, when the stream processor moves from a running state to a failed state, or when the user starts or stops the stream processor.</p>"""
    input: NotRequired[
        "capo_rekognition.types.stream_processor_input.StreamProcessorInput"
    ]
    """<p>Kinesis video stream that provides the source streaming video.</p>"""
    output: NotRequired[
        "capo_rekognition.types.stream_processor_output.StreamProcessorOutput"
    ]
    """<p>Kinesis data stream to which Amazon Rekognition Video puts the analysis results.</p>"""
    role_arn: NotRequired["capo_rekognition.types.role_arn.RoleArn"]
    """<p>ARN of the IAM role that allows access to the stream processor.</p>"""
    settings: NotRequired[
        "capo_rekognition.types.stream_processor_settings.StreamProcessorSettings"
    ]
    """<p>Input parameters used in a streaming video analyzed by a stream processor. You can use <code>FaceSearch</code> to recognize faces in a streaming video, or you can use <code>ConnectedHome</code> to detect labels.</p>"""
    notification_channel: NotRequired[
        "capo_rekognition.types.stream_processor_notification_channel.StreamProcessorNotificationChannel"
    ]
    kms_key_id: NotRequired["capo_rekognition.types.kms_key_id.KmsKeyId"]
    """<p> The identifier for your AWS Key Management Service key (AWS KMS key). This is an optional parameter for label detection stream processors. </p>"""
    regions_of_interest: NotRequired[
        "capo_rekognition.types.regions_of_interest.RegionsOfInterest"
    ]
    """<p> Specifies locations in the frames where Amazon Rekognition checks for objects or people. This is an optional parameter for label detection stream processors. </p>"""
    data_sharing_preference: NotRequired[
        "capo_rekognition.types.stream_processor_data_sharing_preference.StreamProcessorDataSharingPreference"
    ]
    """<p> Shows whether you are sharing data with Rekognition to improve model performance. You can choose this option at the account level or on a per-stream basis. Note that if you opt out at the account level this setting is ignored on individual streams. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeStreamProcessorResponse:
    out: DescribeStreamProcessorResponse = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("StreamProcessorArn") is not None:
        out["stream_processor_arn"] = data["StreamProcessorArn"]
    if data.get("Status") is not None:
        import capo_rekognition.types.stream_processor_status

        out["status"] = (
            capo_rekognition.types.stream_processor_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("CreationTimestamp") is not None:
        import capo_rekognition.types.date_time

        out["creation_timestamp"] = (
            capo_rekognition.types.date_time._deserialize_aws_json_1_1(
                data["CreationTimestamp"]
            )
        )
    if data.get("LastUpdateTimestamp") is not None:
        import capo_rekognition.types.date_time

        out["last_update_timestamp"] = (
            capo_rekognition.types.date_time._deserialize_aws_json_1_1(
                data["LastUpdateTimestamp"]
            )
        )
    if data.get("Input") is not None:
        import capo_rekognition.types.stream_processor_input

        out["input"] = (
            capo_rekognition.types.stream_processor_input._deserialize_aws_json_1_1(
                data["Input"]
            )
        )
    if data.get("Output") is not None:
        import capo_rekognition.types.stream_processor_output

        out["output"] = (
            capo_rekognition.types.stream_processor_output._deserialize_aws_json_1_1(
                data["Output"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("Settings") is not None:
        import capo_rekognition.types.stream_processor_settings

        out["settings"] = (
            capo_rekognition.types.stream_processor_settings._deserialize_aws_json_1_1(
                data["Settings"]
            )
        )
    if data.get("NotificationChannel") is not None:
        import capo_rekognition.types.stream_processor_notification_channel

        out["notification_channel"] = (
            capo_rekognition.types.stream_processor_notification_channel._deserialize_aws_json_1_1(
                data["NotificationChannel"]
            )
        )
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    if data.get("RegionsOfInterest") is not None:
        import capo_rekognition.types.regions_of_interest

        out["regions_of_interest"] = (
            capo_rekognition.types.regions_of_interest._deserialize_aws_json_1_1(
                data["RegionsOfInterest"]
            )
        )
    if data.get("DataSharingPreference") is not None:
        import capo_rekognition.types.stream_processor_data_sharing_preference

        out["data_sharing_preference"] = (
            capo_rekognition.types.stream_processor_data_sharing_preference._deserialize_aws_json_1_1(
                data["DataSharingPreference"]
            )
        )
    return out
