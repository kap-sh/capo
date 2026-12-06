"""Generated from Smithy shape ``com.amazonaws.marketplacereporting#GetDataSubscriptionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_marketplace_reporting.types.data_subscription_identifier
    import capo_marketplace_reporting.types.delivery_method
    import capo_marketplace_reporting.types.delivery_status
    import capo_marketplace_reporting.types.delivery_status_message
    import capo_marketplace_reporting.types.kms_key_arn
    import capo_marketplace_reporting.types.s3_bucket_arn
    import capo_marketplace_reporting.types.seller_dataset_identifier


class GetDataSubscriptionOutput(TypedDict, closed=True):
    data_subscription_identifier: "capo_marketplace_reporting.types.data_subscription_identifier.DataSubscriptionIdentifier"
    dataset_identifier: "capo_marketplace_reporting.types.seller_dataset_identifier.SellerDatasetIdentifier"
    delivery_method: "capo_marketplace_reporting.types.delivery_method.DeliveryMethod"
    s3_arn: "capo_marketplace_reporting.types.s3_bucket_arn.S3BucketArn"
    kms_key_arn: "capo_marketplace_reporting.types.kms_key_arn.KmsKeyArn"
    create_timestamp: "datetime.datetime"
    """When the subscription was created."""
    delivery_completeness: NotRequired["datetime.datetime"]
    """The extract date through which data has been delivered. Absent until the first successful delivery."""
    delivery_status: "capo_marketplace_reporting.types.delivery_status.DeliveryStatus"
    """The lifecycle state of the subscription."""
    delivery_status_message: NotRequired[
        "capo_marketplace_reporting.types.delivery_status_message.DeliveryStatusMessage"
    ]
    """Additional detail about the delivery status, when available."""
    delete_timestamp: NotRequired["datetime.datetime"]
    """When the subscription was deleted. Present only on deleted subscriptions."""


# --- restJson1 ser/de ---
def serialize_json(value: GetDataSubscriptionOutput) -> dict:
    out: dict = {}
    out["dataSubscriptionIdentifier"] = value["data_subscription_identifier"]
    out["datasetIdentifier"] = value["dataset_identifier"]
    import capo_marketplace_reporting.types.delivery_method

    out["deliveryMethod"] = (
        capo_marketplace_reporting.types.delivery_method.serialize_json(
            value["delivery_method"]
        )
    )
    out["s3Arn"] = value["s3_arn"]
    out["kmsKeyArn"] = value["kms_key_arn"]
    import capo_marketplace_reporting.types._prelude.timestamp

    out["createTimestamp"] = (
        capo_marketplace_reporting.types._prelude.timestamp.serialize_json(
            value["create_timestamp"]
        )
    )
    if "delivery_completeness" in value:
        import capo_marketplace_reporting.types._prelude.timestamp

        out["deliveryCompleteness"] = (
            capo_marketplace_reporting.types._prelude.timestamp.serialize_json(
                value["delivery_completeness"]
            )
        )
    import capo_marketplace_reporting.types.delivery_status

    out["deliveryStatus"] = (
        capo_marketplace_reporting.types.delivery_status.serialize_json(
            value["delivery_status"]
        )
    )
    if "delivery_status_message" in value:
        out["deliveryStatusMessage"] = value["delivery_status_message"]
    if "delete_timestamp" in value:
        import capo_marketplace_reporting.types._prelude.timestamp

        out["deleteTimestamp"] = (
            capo_marketplace_reporting.types._prelude.timestamp.serialize_json(
                value["delete_timestamp"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetDataSubscriptionOutput:
    out: GetDataSubscriptionOutput = {}  # type: ignore[typeddict-item]
    if data.get("dataSubscriptionIdentifier") is not None:
        out["data_subscription_identifier"] = data["dataSubscriptionIdentifier"]
    else:
        out["data_subscription_identifier"] = ""
    if data.get("datasetIdentifier") is not None:
        out["dataset_identifier"] = data["datasetIdentifier"]
    else:
        out["dataset_identifier"] = ""
    if data.get("deliveryMethod") is not None:
        import capo_marketplace_reporting.types.delivery_method

        out["delivery_method"] = (
            capo_marketplace_reporting.types.delivery_method.deserialize_json(
                data["deliveryMethod"]
            )
        )
    else:
        import typing

        out["delivery_method"] = typing.cast(
            "capo_marketplace_reporting.types.delivery_method.DeliveryMethod", ""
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
        import capo_marketplace_reporting.types._prelude.timestamp

        out["create_timestamp"] = (
            capo_marketplace_reporting.types._prelude.timestamp.deserialize_json(
                data["createTimestamp"]
            )
        )
    else:
        import datetime

        out["create_timestamp"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("deliveryCompleteness") is not None:
        import capo_marketplace_reporting.types._prelude.timestamp

        out["delivery_completeness"] = (
            capo_marketplace_reporting.types._prelude.timestamp.deserialize_json(
                data["deliveryCompleteness"]
            )
        )
    if data.get("deliveryStatus") is not None:
        import capo_marketplace_reporting.types.delivery_status

        out["delivery_status"] = (
            capo_marketplace_reporting.types.delivery_status.deserialize_json(
                data["deliveryStatus"]
            )
        )
    else:
        import typing

        out["delivery_status"] = typing.cast(
            "capo_marketplace_reporting.types.delivery_status.DeliveryStatus", ""
        )
    if data.get("deliveryStatusMessage") is not None:
        out["delivery_status_message"] = data["deliveryStatusMessage"]
    if data.get("deleteTimestamp") is not None:
        import capo_marketplace_reporting.types._prelude.timestamp

        out["delete_timestamp"] = (
            capo_marketplace_reporting.types._prelude.timestamp.deserialize_json(
                data["deleteTimestamp"]
            )
        )
    return out
