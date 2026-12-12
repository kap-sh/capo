"""Generated from Smithy shape ``com.amazonaws.startups#SpendSummaryCostBreakdownEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_startups.types.iso8601_date
    import capo_startups.types.spend_summary_cost_breakdown_services


class SpendSummaryCostBreakdownEntry(TypedDict, closed=True):
    start: "capo_startups.types.iso8601_date.Iso8601Date"
    """The first day this entry represents, inclusive"""
    end: "capo_startups.types.iso8601_date.Iso8601Date"
    """The last day this entry represents, inclusive"""
    services: "capo_startups.types.spend_summary_cost_breakdown_services.SpendSummaryCostBreakdownServices"
    """The per-service contribution"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SpendSummaryCostBreakdownEntry) -> dict:
    out: dict = {}
    out["start"] = value["start"]
    out["end"] = value["end"]
    import capo_startups.types.spend_summary_cost_breakdown_services

    out["services"] = (
        capo_startups.types.spend_summary_cost_breakdown_services.serialize_cbor(
            value["services"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> SpendSummaryCostBreakdownEntry:
    out: SpendSummaryCostBreakdownEntry = {}  # type: ignore[typeddict-item]
    if data.get("start") is not None:
        out["start"] = data["start"]
    else:
        out["start"] = ""
    if data.get("end") is not None:
        out["end"] = data["end"]
    else:
        out["end"] = ""
    if data.get("services") is not None:
        import capo_startups.types.spend_summary_cost_breakdown_services

        out["services"] = (
            capo_startups.types.spend_summary_cost_breakdown_services.deserialize_cbor(
                data["services"]
            )
        )
    else:
        out["services"] = {}
    return out
