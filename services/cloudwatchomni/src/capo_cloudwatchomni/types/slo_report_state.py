"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloReportState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.slo_no_data_reason
    import capo_cloudwatchomni.types.slo_state


class SloReportState(TypedDict, closed=True):
    value: "capo_cloudwatchomni.types.slo_state.SloState"
    """The current state of the SLO."""
    no_data_reason: NotRequired[
        "capo_cloudwatchomni.types.slo_no_data_reason.SloNoDataReason"
    ]
    """Why the SLO cannot be measured. Set only when the state is NODATA."""
    transitioned_at: NotRequired["datetime.datetime"]
    """When the state last changed. Absent when the SLO has not been evaluated yet."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SloReportState) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.slo_state

    out["value"] = capo_cloudwatchomni.types.slo_state.serialize_cbor(value["value"])
    if "no_data_reason" in value:
        out["noDataReason"] = value["no_data_reason"]
    if "transitioned_at" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["transitionedAt"] = (
            capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
                value["transitioned_at"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> SloReportState:
    out: SloReportState = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        import capo_cloudwatchomni.types.slo_state

        out["value"] = capo_cloudwatchomni.types.slo_state.deserialize_cbor(
            data["value"]
        )
    else:
        import typing

        out["value"] = typing.cast("capo_cloudwatchomni.types.slo_state.SloState", "")
    if data.get("noDataReason") is not None:
        out["no_data_reason"] = data["noDataReason"]
    if data.get("transitionedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["transitioned_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["transitionedAt"]
            )
        )
    return out
