"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#KeyFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.key_filter_value

KeyFilterValues: TypeAlias = list[
    "capo_cloudwatchomni.types.key_filter_value.KeyFilterValue"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: KeyFilterValues) -> list:
    return list(value)
