"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TraceAttributeValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.trace_attribute_value

TraceAttributeValueList: TypeAlias = list[
    "capo_cloudwatchomni.types.trace_attribute_value.TraceAttributeValue"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> TraceAttributeValueList:
    import capo_cloudwatchomni.types.trace_attribute_value

    out: TraceAttributeValueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatchomni.types.trace_attribute_value._deserialize_cbor(item)
        )
    return out
