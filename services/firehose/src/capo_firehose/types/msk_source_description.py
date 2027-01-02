"""Generated from Smithy shape ``com.amazonaws.firehose#MSKSourceDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_firehose.types.authentication_configuration
    import capo_firehose.types.delivery_start_timestamp
    import capo_firehose.types.msk_cluster_arn
    import capo_firehose.types.read_from_timestamp
    import capo_firehose.types.topic_name


class MSKSourceDescription(TypedDict, closed=True):
    msk_cluster_arn: NotRequired["capo_firehose.types.msk_cluster_arn.MSKClusterARN"]
    """<p>The ARN of the Amazon MSK cluster.</p>"""
    topic_name: NotRequired["capo_firehose.types.topic_name.TopicName"]
    """<p>The topic name within the Amazon MSK cluster.</p>"""
    authentication_configuration: NotRequired[
        "capo_firehose.types.authentication_configuration.AuthenticationConfiguration"
    ]
    """<p>The authentication configuration of the Amazon MSK cluster.</p>"""
    delivery_start_timestamp: NotRequired[
        "capo_firehose.types.delivery_start_timestamp.DeliveryStartTimestamp"
    ]
    """<p>Firehose starts retrieving records from the topic within the Amazon MSK cluster starting with this timestamp.</p>"""
    read_from_timestamp: NotRequired[
        "capo_firehose.types.read_from_timestamp.ReadFromTimestamp"
    ]
    """<p>The start date and time in UTC for the offset position within your MSK topic from where Firehose begins to read. By default, this is set to timestamp when Firehose becomes Active. </p> <p>If you want to create a Firehose stream with Earliest start position from SDK or CLI, you need to set the <code>ReadFromTimestampUTC</code> parameter to Epoch (1970-01-01T00:00:00Z). </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MSKSourceDescription:
    out: MSKSourceDescription = {}  # type: ignore[typeddict-item]
    if data.get("MSKClusterARN") is not None:
        out["msk_cluster_arn"] = data["MSKClusterARN"]
    if data.get("TopicName") is not None:
        out["topic_name"] = data["TopicName"]
    if data.get("AuthenticationConfiguration") is not None:
        import capo_firehose.types.authentication_configuration

        out["authentication_configuration"] = (
            capo_firehose.types.authentication_configuration._deserialize_aws_json_1_1(
                data["AuthenticationConfiguration"]
            )
        )
    if data.get("DeliveryStartTimestamp") is not None:
        import capo_firehose.types.delivery_start_timestamp

        out["delivery_start_timestamp"] = (
            capo_firehose.types.delivery_start_timestamp._deserialize_aws_json_1_1(
                data["DeliveryStartTimestamp"]
            )
        )
    if data.get("ReadFromTimestamp") is not None:
        import capo_firehose.types.read_from_timestamp

        out["read_from_timestamp"] = (
            capo_firehose.types.read_from_timestamp._deserialize_aws_json_1_1(
                data["ReadFromTimestamp"]
            )
        )
    return out
