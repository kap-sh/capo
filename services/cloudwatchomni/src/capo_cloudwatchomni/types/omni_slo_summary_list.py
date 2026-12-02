"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#OmniSloSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.omni_slo_summary

OmniSloSummaryList: TypeAlias = list[
    "capo_cloudwatchomni.types.omni_slo_summary.OmniSloSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OmniSloSummaryList) -> list:
    import capo_cloudwatchomni.types.omni_slo_summary

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.omni_slo_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> OmniSloSummaryList:
    import capo_cloudwatchomni.types.omni_slo_summary

    out: OmniSloSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.omni_slo_summary.deserialize_cbor(item))
    return out
