"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#BatchGetOmniSloReportOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_report_error_list
    import capo_cloudwatchomni.types.slo_report_list


class BatchGetOmniSloReportOutput(TypedDict, closed=True):
    reports: "capo_cloudwatchomni.types.slo_report_list.SloReportList"
    """One report for each requested SLO that exists in the space."""
    errors: "capo_cloudwatchomni.types.slo_report_error_list.SloReportErrorList"
    """One entry for each requested SLO that could not be reported on."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchGetOmniSloReportOutput) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.slo_report_list

    out["reports"] = capo_cloudwatchomni.types.slo_report_list.serialize_cbor(
        value["reports"]
    )
    import capo_cloudwatchomni.types.slo_report_error_list

    out["errors"] = capo_cloudwatchomni.types.slo_report_error_list.serialize_cbor(
        value["errors"]
    )
    return out


def deserialize_cbor(data: dict) -> BatchGetOmniSloReportOutput:
    out: BatchGetOmniSloReportOutput = {}  # type: ignore[typeddict-item]
    if data.get("reports") is not None:
        import capo_cloudwatchomni.types.slo_report_list

        out["reports"] = capo_cloudwatchomni.types.slo_report_list.deserialize_cbor(
            data["reports"]
        )
    else:
        out["reports"] = []
    if data.get("errors") is not None:
        import capo_cloudwatchomni.types.slo_report_error_list

        out["errors"] = (
            capo_cloudwatchomni.types.slo_report_error_list.deserialize_cbor(
                data["errors"]
            )
        )
    else:
        out["errors"] = []
    return out
