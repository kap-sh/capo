"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloReportError``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_id
    import capo_cloudwatchomni.types.slo_report_error_code


class SloReportError(TypedDict, closed=True):
    slo_id: "capo_cloudwatchomni.types.slo_id.SloId"
    """The identifier of the SLO, as requested."""
    error_code: "capo_cloudwatchomni.types.slo_report_error_code.SloReportErrorCode"
    """Why the SLO could not be reported on."""
    message: "str"
    """A description of the error."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SloReportError) -> dict:
    out: dict = {}
    out["sloId"] = value["slo_id"]
    import capo_cloudwatchomni.types.slo_report_error_code

    out["errorCode"] = capo_cloudwatchomni.types.slo_report_error_code.serialize_cbor(
        value["error_code"]
    )
    out["message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> SloReportError:
    out: SloReportError = {}  # type: ignore[typeddict-item]
    if data.get("sloId") is not None:
        out["slo_id"] = data["sloId"]
    else:
        out["slo_id"] = ""
    if data.get("errorCode") is not None:
        import capo_cloudwatchomni.types.slo_report_error_code

        out["error_code"] = (
            capo_cloudwatchomni.types.slo_report_error_code.deserialize_cbor(
                data["errorCode"]
            )
        )
    else:
        import typing

        out["error_code"] = typing.cast(
            "capo_cloudwatchomni.types.slo_report_error_code.SloReportErrorCode", ""
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out
