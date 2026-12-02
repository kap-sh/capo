"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#MetricOperationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.operation_name

MetricOperationList: TypeAlias = list[
    "capo_cloudwatchomni.types.operation_name.OperationName"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: MetricOperationList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> MetricOperationList:
    return [item for item in data if item is not None]
