"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#VerdictCheckList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.verdict_check

VerdictCheckList: TypeAlias = list[
    "capo_cloudwatchomni.types.verdict_check.VerdictCheck"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: VerdictCheckList) -> list:
    import capo_cloudwatchomni.types.verdict_check

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.verdict_check.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> VerdictCheckList:
    import capo_cloudwatchomni.types.verdict_check

    out: VerdictCheckList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.verdict_check.deserialize_cbor(item))
    return out
