"""Generated from Smithy shape ``com.amazonaws.datasync#FilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datasync.types.filter_attribute_value

FilterValues: TypeAlias = list[
    "capo_datasync.types.filter_attribute_value.FilterAttributeValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FilterValues) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FilterValues) -> list:
    return list(value)
