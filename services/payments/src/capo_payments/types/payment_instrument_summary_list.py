"""Generated from Smithy shape ``com.amazonaws.payments#PaymentInstrumentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_payments.types.payment_instrument_summary

PaymentInstrumentSummaryList: TypeAlias = list[
    "capo_payments.types.payment_instrument_summary.PaymentInstrumentSummary"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: PaymentInstrumentSummaryList) -> list:
    import capo_payments.types.payment_instrument_summary

    out: list = []
    for item in value:
        out.append(
            capo_payments.types.payment_instrument_summary.serialize_aws_json_1_0(item)
        )
    return out


def deserialize_aws_json_1_0(data: list) -> PaymentInstrumentSummaryList:
    import capo_payments.types.payment_instrument_summary

    out: PaymentInstrumentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_payments.types.payment_instrument_summary.deserialize_aws_json_1_0(
                item
            )
        )
    return out
