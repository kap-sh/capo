"""Generated from Smithy shape ``com.amazonaws.payments#SettlementStatus``."""

from typing import Literal, TypeAlias, cast

SettlementStatus: TypeAlias = Literal[
    "OPEN",
    "CLOSED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SettlementStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> SettlementStatus:
    return cast(SettlementStatus, data)
