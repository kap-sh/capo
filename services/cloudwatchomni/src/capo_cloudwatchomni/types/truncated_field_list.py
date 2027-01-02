"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TruncatedFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.truncated_field

TruncatedFieldList: TypeAlias = list[
    "capo_cloudwatchomni.types.truncated_field.TruncatedField"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TruncatedFieldList) -> list:
    import capo_cloudwatchomni.types.truncated_field

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.truncated_field._serialize_cbor(item))
    return out
