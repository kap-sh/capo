"""Generated from Smithy shape ``com.amazonaws.invoicing#SellerOfRecords``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_invoicing.types.basic_string_without_space

SellerOfRecords: TypeAlias = list[
    "capo_invoicing.types.basic_string_without_space.BasicStringWithoutSpace"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SellerOfRecords) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> SellerOfRecords:
    return [item for item in data if item is not None]
