"""Generated from Smithy shape ``com.amazonaws.comprehend#CustomerInputStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.customer_input_string

CustomerInputStringList: TypeAlias = list[
    "capo_comprehend.types.customer_input_string.CustomerInputString"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CustomerInputStringList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CustomerInputStringList) -> list:
    return list(value)
