"""Generated from Smithy shape ``com.amazonaws.startups#SpendSummaryCostBreakdownServices``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_startups.types.currency_amount
    import capo_startups.types.spend_summary_service_name

SpendSummaryCostBreakdownServices: TypeAlias = dict[
    "capo_startups.types.spend_summary_service_name.SpendSummaryServiceName",
    "capo_startups.types.currency_amount.CurrencyAmount",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(input_to_serialize: SpendSummaryCostBreakdownServices) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def deserialize_cbor(data: dict) -> SpendSummaryCostBreakdownServices:
    out: SpendSummaryCostBreakdownServices = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
