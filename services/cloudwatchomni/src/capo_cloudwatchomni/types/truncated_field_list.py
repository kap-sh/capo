"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TruncatedFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.truncated_field

TruncatedFieldList: TypeAlias = list[
    "capo_cloudwatchomni.types.truncated_field.TruncatedField"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TruncatedFieldList) -> list:
    import capo_cloudwatchomni.types.truncated_field

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.truncated_field.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> TruncatedFieldList:
    import capo_cloudwatchomni.types.truncated_field

    out: TruncatedFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.truncated_field.deserialize_cbor(item))
    return out
