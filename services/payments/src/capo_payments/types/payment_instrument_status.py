"""Generated from Smithy shape ``com.amazonaws.payments#PaymentInstrumentStatus``."""

from typing import Literal, TypeAlias, cast

PaymentInstrumentStatus: TypeAlias = Literal[
    "ACTIVE",
    "PENDING_SETUP",
    "SETUP_IN_PROGRESS",
    "INVALID",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> PaymentInstrumentStatus:
    return cast(PaymentInstrumentStatus, data)
