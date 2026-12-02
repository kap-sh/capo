"""Generated from Smithy shape ``com.amazonaws.acm#InventoryNotificationDeliveryStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_acm.types.inventory_notification_delivery_status_code


class InventoryNotificationDeliveryStatus(TypedDict, closed=True):
    status: "capo_acm.types.inventory_notification_delivery_status_code.InventoryNotificationDeliveryStatusCode"
    """The latest outcome."""
    updated_at: NotRequired["datetime.datetime"]
    """When Status last changed. Can be absent while PENDING_VERIFICATION."""
    message: NotRequired["str"]
    """Why verification or delivery failed. Present only for VERIFICATION_FAILED and DELIVERY_FAILED."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryNotificationDeliveryStatus) -> dict:
    out: dict = {}
    import capo_acm.types.inventory_notification_delivery_status_code

    out["Status"] = (
        capo_acm.types.inventory_notification_delivery_status_code.serialize_aws_json_1_1(
            value["status"]
        )
    )
    if "updated_at" in value:
        import capo_acm.types._prelude.timestamp

        out["UpdatedAt"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
            value["updated_at"]
        )
    if "message" in value:
        out["Message"] = value["message"]
    return out


def deserialize_aws_json_1_1(data: dict) -> InventoryNotificationDeliveryStatus:
    out: InventoryNotificationDeliveryStatus = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_acm.types.inventory_notification_delivery_status_code

        out["status"] = (
            capo_acm.types.inventory_notification_delivery_status_code.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_acm.types.inventory_notification_delivery_status_code.InventoryNotificationDeliveryStatusCode",
            "",
        )
    if data.get("UpdatedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["updated_at"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
