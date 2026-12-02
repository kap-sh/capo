"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloReport``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.slo_id
    import capo_cloudwatchomni.types.slo_report_burn_rate
    import capo_cloudwatchomni.types.slo_report_state


class SloReport(TypedDict, closed=True):
    slo_id: "capo_cloudwatchomni.types.slo_id.SloId"
    """The identifier of the SLO, as requested."""
    state: "capo_cloudwatchomni.types.slo_report_state.SloReportState"
    """The current state of the SLO."""
    measured_at: "datetime.datetime"
    """The time the report was computed. The same for every report in a response. The figures reflect readings published shortly before this time; a reading too old to use leaves the figures absent rather than reporting a stale value."""
    attainment: NotRequired["float"]
    """The percentage of good events or good periods over the SLO's own window, from 0 to 100."""
    error_budget_consumed_ratio: NotRequired["float"]
    """The share of the error budget consumed over the window: 0 means untouched, 1 means used up, and above 1 means overspent."""
    burn_rate: NotRequired[
        "capo_cloudwatchomni.types.slo_report_burn_rate.SloReportBurnRate"
    ]
    """The burn rate over the requested window."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SloReport) -> dict:
    out: dict = {}
    out["sloId"] = value["slo_id"]
    import capo_cloudwatchomni.types.slo_report_state

    out["state"] = capo_cloudwatchomni.types.slo_report_state.serialize_cbor(
        value["state"]
    )
    import capo_cloudwatchomni.types._prelude.timestamp

    out["measuredAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
        value["measured_at"]
    )
    if "attainment" in value:
        out["attainment"] = value["attainment"]
    if "error_budget_consumed_ratio" in value:
        out["errorBudgetConsumedRatio"] = value["error_budget_consumed_ratio"]
    if "burn_rate" in value:
        import capo_cloudwatchomni.types.slo_report_burn_rate

        out["burnRate"] = capo_cloudwatchomni.types.slo_report_burn_rate.serialize_cbor(
            value["burn_rate"]
        )
    return out


def deserialize_cbor(data: dict) -> SloReport:
    out: SloReport = {}  # type: ignore[typeddict-item]
    if data.get("sloId") is not None:
        out["slo_id"] = data["sloId"]
    else:
        out["slo_id"] = ""
    if data.get("state") is not None:
        import capo_cloudwatchomni.types.slo_report_state

        out["state"] = capo_cloudwatchomni.types.slo_report_state.deserialize_cbor(
            data["state"]
        )
    else:
        raise DeserializationError("SloReport.state required")
    if data.get("measuredAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["measured_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["measuredAt"]
            )
        )
    else:
        import datetime

        out["measured_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("attainment") is not None:
        out["attainment"] = float(data["attainment"])
    if data.get("errorBudgetConsumedRatio") is not None:
        out["error_budget_consumed_ratio"] = float(data["errorBudgetConsumedRatio"])
    if data.get("burnRate") is not None:
        import capo_cloudwatchomni.types.slo_report_burn_rate

        out["burn_rate"] = (
            capo_cloudwatchomni.types.slo_report_burn_rate.deserialize_cbor(
                data["burnRate"]
            )
        )
    return out
