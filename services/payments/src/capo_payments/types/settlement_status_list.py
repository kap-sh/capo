"""Generated from Smithy shape ``com.amazonaws.payments#SettlementStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_payments.types.settlement_status

SettlementStatusList: TypeAlias = list[
    "capo_payments.types.settlement_status.SettlementStatus"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: SettlementStatusList) -> list:
    import capo_payments.types.settlement_status

    out: list = []
    for item in value:
        out.append(capo_payments.types.settlement_status.serialize_aws_json_1_0(item))
    return out


def deserialize_aws_json_1_0(data: list) -> SettlementStatusList:
    import capo_payments.types.settlement_status

    out: SettlementStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_payments.types.settlement_status.deserialize_aws_json_1_0(item))
    return out
