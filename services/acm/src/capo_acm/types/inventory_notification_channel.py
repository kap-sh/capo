"""Generated from Smithy shape ``com.amazonaws.acm#InventoryNotificationChannel``."""

from typing import Literal, TypeAlias, cast

"""Where expiry notifications are delivered. Values can be added; clients must accept values they do not know."""
InventoryNotificationChannel: TypeAlias = Literal["SNS",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryNotificationChannel) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> InventoryNotificationChannel:
    return cast(InventoryNotificationChannel, data)
