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
def _deserialize_aws_json_1_1(data: dict) -> InventoryNotificationDeliveryStatus:
    out: InventoryNotificationDeliveryStatus = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_acm.types.inventory_notification_delivery_status_code

        out["status"] = (
            capo_acm.types.inventory_notification_delivery_status_code._deserialize_aws_json_1_1(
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

        out["updated_at"] = capo_acm.types._prelude.timestamp._deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
