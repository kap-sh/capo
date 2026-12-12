"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#GetDataSubscriptionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_partnercentral_analytics.types.catalog
    import capo_partnercentral_analytics.types.data_subscription_identifier
    import capo_partnercentral_analytics.types.dataset_name
    import capo_partnercentral_analytics.types.delivery_method
    import capo_partnercentral_analytics.types.delivery_state
    import capo_partnercentral_analytics.types.delivery_state_message
    import capo_partnercentral_analytics.types.delivery_status
    import capo_partnercentral_analytics.types.delivery_status_message
    import capo_partnercentral_analytics.types.initial_delivery_progress
    import capo_partnercentral_analytics.types.kms_key_arn
    import capo_partnercentral_analytics.types.s3_bucket_arn


class GetDataSubscriptionOutput(TypedDict, closed=True):
    data_subscription_identifier: "capo_partnercentral_analytics.types.data_subscription_identifier.DataSubscriptionIdentifier"
    catalog: "capo_partnercentral_analytics.types.catalog.Catalog"
    dataset_name: "capo_partnercentral_analytics.types.dataset_name.DatasetName"
    delivery_method: (
        "capo_partnercentral_analytics.types.delivery_method.DeliveryMethod"
    )
    s3_arn: "capo_partnercentral_analytics.types.s3_bucket_arn.S3BucketArn"
    kms_key_arn: "capo_partnercentral_analytics.types.kms_key_arn.KmsKeyArn"
    create_timestamp: "datetime.datetime"
    """When the subscription was created."""
    delivery_completeness: NotRequired["datetime.datetime"]
    """The extract date through which data has been delivered. Absent until the first successful delivery."""
    delivery_status: (
        "capo_partnercentral_analytics.types.delivery_status.DeliveryStatus"
    )
    """The lifecycle state of the subscription."""
    delivery_status_message: NotRequired[
        "capo_partnercentral_analytics.types.delivery_status_message.DeliveryStatusMessage"
    ]
    """Additional detail about the delivery status, when available."""
    delete_timestamp: NotRequired["datetime.datetime"]
    """When the subscription was deleted. Present only on deleted subscriptions."""
    delivery_state: NotRequired[
        "capo_partnercentral_analytics.types.delivery_state.DeliveryState"
    ]
    """The delivery state of the subscription, summarizing whether data is arriving in your bucket as expected. See DeliveryState for what each value means. Absent when the service cannot determine it."""
    delivered_through: NotRequired["datetime.datetime"]
    """The extract date through which data has been delivered to your bucket. Same value as deliveryCompleteness; prefer this member. Absent until the first successful delivery."""
    last_delivery_time: NotRequired["datetime.datetime"]
    """When the most recent delivery cycle finished. Absent until a delivery cycle has finished."""
    delivery_state_message: NotRequired[
        "capo_partnercentral_analytics.types.delivery_state_message.DeliveryStateMessage"
    ]
    """A message that explains the delivery state. Present when deliveryState is ACTION_NEEDED, where it describes why the last write to your bucket was refused so you can fix the bucket policy or KMS key."""
    initial_delivery_progress: NotRequired[
        "capo_partnercentral_analytics.types.initial_delivery_progress.InitialDeliveryProgress"
    ]
    """How far the first fill of the dataset's history has progressed. Present only when deliveryState is INITIAL_DELIVERY."""


# --- restJson1 ser/de ---
def serialize_json(value: GetDataSubscriptionOutput) -> dict:
    out: dict = {}
    out["dataSubscriptionIdentifier"] = value["data_subscription_identifier"]
    out["catalog"] = value["catalog"]
    out["datasetName"] = value["dataset_name"]
    import capo_partnercentral_analytics.types.delivery_method

    out["deliveryMethod"] = (
        capo_partnercentral_analytics.types.delivery_method.serialize_json(
            value["delivery_method"]
        )
    )
    out["s3Arn"] = value["s3_arn"]
    out["kmsKeyArn"] = value["kms_key_arn"]
    import capo_partnercentral_analytics.types._prelude.timestamp

    out["createTimestamp"] = (
        capo_partnercentral_analytics.types._prelude.timestamp.serialize_json(
            value["create_timestamp"]
        )
    )
    if "delivery_completeness" in value:
        import capo_partnercentral_analytics.types._prelude.timestamp

        out["deliveryCompleteness"] = (
            capo_partnercentral_analytics.types._prelude.timestamp.serialize_json(
                value["delivery_completeness"]
            )
        )
    import capo_partnercentral_analytics.types.delivery_status

    out["deliveryStatus"] = (
        capo_partnercentral_analytics.types.delivery_status.serialize_json(
            value["delivery_status"]
        )
    )
    if "delivery_status_message" in value:
        out["deliveryStatusMessage"] = value["delivery_status_message"]
    if "delete_timestamp" in value:
        import capo_partnercentral_analytics.types._prelude.timestamp

        out["deleteTimestamp"] = (
            capo_partnercentral_analytics.types._prelude.timestamp.serialize_json(
                value["delete_timestamp"]
            )
        )
    if "delivery_state" in value:
        import capo_partnercentral_analytics.types.delivery_state

        out["deliveryState"] = (
            capo_partnercentral_analytics.types.delivery_state.serialize_json(
                value["delivery_state"]
            )
        )
    if "delivered_through" in value:
        import capo_partnercentral_analytics.types._prelude.timestamp

        out["deliveredThrough"] = (
            capo_partnercentral_analytics.types._prelude.timestamp.serialize_json(
                value["delivered_through"]
            )
        )
    if "last_delivery_time" in value:
        import capo_partnercentral_analytics.types._prelude.timestamp

        out["lastDeliveryTime"] = (
            capo_partnercentral_analytics.types._prelude.timestamp.serialize_json(
                value["last_delivery_time"]
            )
        )
    if "delivery_state_message" in value:
        out["deliveryStateMessage"] = value["delivery_state_message"]
    if "initial_delivery_progress" in value:
        import capo_partnercentral_analytics.types.initial_delivery_progress

        out["initialDeliveryProgress"] = (
            capo_partnercentral_analytics.types.initial_delivery_progress.serialize_json(
                value["initial_delivery_progress"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetDataSubscriptionOutput:
    out: GetDataSubscriptionOutput = {}  # type: ignore[typeddict-item]
    if data.get("dataSubscriptionIdentifier") is not None:
        out["data_subscription_identifier"] = data["dataSubscriptionIdentifier"]
    else:
        out["data_subscription_identifier"] = ""
    if data.get("catalog") is not None:
        out["catalog"] = data["catalog"]
    else:
        out["catalog"] = ""
    if data.get("datasetName") is not None:
        out["dataset_name"] = data["datasetName"]
    else:
        out["dataset_name"] = ""
    if data.get("deliveryMethod") is not None:
        import capo_partnercentral_analytics.types.delivery_method

        out["delivery_method"] = (
            capo_partnercentral_analytics.types.delivery_method.deserialize_json(
                data["deliveryMethod"]
            )
        )
    else:
        import typing

        out["delivery_method"] = typing.cast(
            "capo_partnercentral_analytics.types.delivery_method.DeliveryMethod", ""
        )
    if data.get("s3Arn") is not None:
        out["s3_arn"] = data["s3Arn"]
    else:
        out["s3_arn"] = ""
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    else:
        out["kms_key_arn"] = ""
    if data.get("createTimestamp") is not None:
        import capo_partnercentral_analytics.types._prelude.timestamp

        out["create_timestamp"] = (
            capo_partnercentral_analytics.types._prelude.timestamp.deserialize_json(
                data["createTimestamp"]
            )
        )
    else:
        import datetime

        out["create_timestamp"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("deliveryCompleteness") is not None:
        import capo_partnercentral_analytics.types._prelude.timestamp

        out["delivery_completeness"] = (
            capo_partnercentral_analytics.types._prelude.timestamp.deserialize_json(
                data["deliveryCompleteness"]
            )
        )
    if data.get("deliveryStatus") is not None:
        import capo_partnercentral_analytics.types.delivery_status

        out["delivery_status"] = (
            capo_partnercentral_analytics.types.delivery_status.deserialize_json(
                data["deliveryStatus"]
            )
        )
    else:
        import typing

        out["delivery_status"] = typing.cast(
            "capo_partnercentral_analytics.types.delivery_status.DeliveryStatus", ""
        )
    if data.get("deliveryStatusMessage") is not None:
        out["delivery_status_message"] = data["deliveryStatusMessage"]
    if data.get("deleteTimestamp") is not None:
        import capo_partnercentral_analytics.types._prelude.timestamp

        out["delete_timestamp"] = (
            capo_partnercentral_analytics.types._prelude.timestamp.deserialize_json(
                data["deleteTimestamp"]
            )
        )
    if data.get("deliveryState") is not None:
        import capo_partnercentral_analytics.types.delivery_state

        out["delivery_state"] = (
            capo_partnercentral_analytics.types.delivery_state.deserialize_json(
                data["deliveryState"]
            )
        )
    if data.get("deliveredThrough") is not None:
        import capo_partnercentral_analytics.types._prelude.timestamp

        out["delivered_through"] = (
            capo_partnercentral_analytics.types._prelude.timestamp.deserialize_json(
                data["deliveredThrough"]
            )
        )
    if data.get("lastDeliveryTime") is not None:
        import capo_partnercentral_analytics.types._prelude.timestamp

        out["last_delivery_time"] = (
            capo_partnercentral_analytics.types._prelude.timestamp.deserialize_json(
                data["lastDeliveryTime"]
            )
        )
    if data.get("deliveryStateMessage") is not None:
        out["delivery_state_message"] = data["deliveryStateMessage"]
    if data.get("initialDeliveryProgress") is not None:
        import capo_partnercentral_analytics.types.initial_delivery_progress

        out["initial_delivery_progress"] = (
            capo_partnercentral_analytics.types.initial_delivery_progress.deserialize_json(
                data["initialDeliveryProgress"]
            )
        )
    return out
