"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#LookupSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.lookup_summary

LookupSummaryList: TypeAlias = list[
    "capo_cloudwatchomni.types.lookup_summary.LookupSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: LookupSummaryList) -> list:
    import capo_cloudwatchomni.types.lookup_summary

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.lookup_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> LookupSummaryList:
    import capo_cloudwatchomni.types.lookup_summary

    out: LookupSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.lookup_summary.deserialize_cbor(item))
    return out
