"""Generated from Smithy shape ``com.amazonaws.acm#InventoryNotificationFrequency``."""

from typing import Literal, TypeAlias, cast

"""How often a notification is sent for a certificate within LeadTimeDays. Values can be added; clients must accept values they do not know."""
InventoryNotificationFrequency: TypeAlias = Literal[
    "ONCE",
    "DAILY",
    "WEEKLY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryNotificationFrequency) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> InventoryNotificationFrequency:
    return cast(InventoryNotificationFrequency, data)
