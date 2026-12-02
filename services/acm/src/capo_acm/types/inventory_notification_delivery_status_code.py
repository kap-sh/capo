"""Generated from Smithy shape ``com.amazonaws.acm#InventoryNotificationDeliveryStatusCode``."""

from typing import Literal, TypeAlias, cast

"""The verification or delivery outcome for the configured topic. Values can be added; clients must accept values they do not know."""
InventoryNotificationDeliveryStatusCode: TypeAlias = Literal[
    "PENDING_VERIFICATION",
    "VERIFIED",
    "VERIFICATION_FAILED",
    "DELIVERED",
    "DELIVERY_FAILED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryNotificationDeliveryStatusCode) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> InventoryNotificationDeliveryStatusCode:
    return cast(InventoryNotificationDeliveryStatusCode, data)
