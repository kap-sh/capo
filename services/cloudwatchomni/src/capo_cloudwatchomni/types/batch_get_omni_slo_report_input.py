"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#BatchGetOmniSloReportInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_report_burn_rate_input
    import capo_cloudwatchomni.types.slo_report_id_list
    import capo_cloudwatchomni.types.space_id


class BatchGetOmniSloReportInput(TypedDict, closed=True):
    space_id: "capo_cloudwatchomni.types.space_id.SpaceId"
    """The unique ID of the space that owns the SLOs."""
    slo_ids: "capo_cloudwatchomni.types.slo_report_id_list.SloReportIdList"
    """The SLOs to report on: 1 to 50 identifiers, each at most once."""
    burn_rate: NotRequired[
        "capo_cloudwatchomni.types.slo_report_burn_rate_input.SloReportBurnRateInput"
    ]
    """The burn-rate window. Omitted means a 60-minute window."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchGetOmniSloReportInput) -> dict:
    out: dict = {}
    out["spaceId"] = value["space_id"]
    import capo_cloudwatchomni.types.slo_report_id_list

    out["sloIds"] = capo_cloudwatchomni.types.slo_report_id_list._serialize_cbor(
        value["slo_ids"]
    )
    if "burn_rate" in value:
        import capo_cloudwatchomni.types.slo_report_burn_rate_input

        out["burnRate"] = (
            capo_cloudwatchomni.types.slo_report_burn_rate_input._serialize_cbor(
                value["burn_rate"]
            )
        )
    return out
