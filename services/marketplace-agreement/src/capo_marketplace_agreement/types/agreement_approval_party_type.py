"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#AgreementApprovalPartyType``."""

from typing import Literal, TypeAlias

AgreementApprovalPartyType: TypeAlias = Literal[
    "REQUESTER",
    "AWS_ORGANIZATION_ADMIN",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AgreementApprovalPartyType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgreementApprovalPartyType) -> str:
    return value
