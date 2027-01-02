"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#Regions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_payment_cryptography.types.region

Regions: TypeAlias = list["capo_payment_cryptography.types.region.Region"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Regions) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> Regions:
    return [item for item in data if item is not None]
