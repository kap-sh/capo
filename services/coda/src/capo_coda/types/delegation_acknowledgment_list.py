"""Generated from Smithy shape ``com.amazonaws.coda#DelegationAcknowledgmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.delegation_acknowledgment

DelegationAcknowledgmentList: TypeAlias = list[
    "capo_coda.types.delegation_acknowledgment.DelegationAcknowledgment"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: DelegationAcknowledgmentList) -> list:
    import capo_coda.types.delegation_acknowledgment

    out: list = []
    for item in value:
        out.append(
            capo_coda.types.delegation_acknowledgment.serialize_aws_json_1_0(item)
        )
    return out


def deserialize_aws_json_1_0(data: list) -> DelegationAcknowledgmentList:
    import capo_coda.types.delegation_acknowledgment

    out: DelegationAcknowledgmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_coda.types.delegation_acknowledgment.deserialize_aws_json_1_0(item)
        )
    return out
