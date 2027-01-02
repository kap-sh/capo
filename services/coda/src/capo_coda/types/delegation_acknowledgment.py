"""Generated from Smithy shape ``com.amazonaws.coda#DelegationAcknowledgment``."""

from typing import Literal, TypeAlias, cast

"""<p>An acknowledgment that the customer makes when accepting a delegation.</p>"""
DelegationAcknowledgment: TypeAlias = Literal["POLICY_AND_SCOPE_REVIEWED",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DelegationAcknowledgment) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> DelegationAcknowledgment:
    return cast(DelegationAcknowledgment, data)
