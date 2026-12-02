"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#LookupColumnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.lookup_column_name

LookupColumnList: TypeAlias = list[
    "capo_cloudwatchomni.types.lookup_column_name.LookupColumnName"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: LookupColumnList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> LookupColumnList:
    return [item for item in data if item is not None]
