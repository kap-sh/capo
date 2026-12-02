"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloReportErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_report_error

SloReportErrorList: TypeAlias = list[
    "capo_cloudwatchomni.types.slo_report_error.SloReportError"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SloReportErrorList) -> list:
    import capo_cloudwatchomni.types.slo_report_error

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.slo_report_error.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> SloReportErrorList:
    import capo_cloudwatchomni.types.slo_report_error

    out: SloReportErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.slo_report_error.deserialize_cbor(item))
    return out
