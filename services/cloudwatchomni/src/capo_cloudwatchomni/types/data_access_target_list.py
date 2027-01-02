"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DataAccessTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.data_access_target

DataAccessTargetList: TypeAlias = list[
    "capo_cloudwatchomni.types.data_access_target.DataAccessTarget"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DataAccessTargetList) -> list:
    import capo_cloudwatchomni.types.data_access_target

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.data_access_target._serialize_cbor(item))
    return out
