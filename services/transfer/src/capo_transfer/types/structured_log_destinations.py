"""Generated from Smithy shape ``com.amazonaws.transfer#StructuredLogDestinations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.arn

StructuredLogDestinations: TypeAlias = list["capo_transfer.types.arn.Arn"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StructuredLogDestinations) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> StructuredLogDestinations:
    return [item for item in data if item is not None]
