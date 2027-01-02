"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#ResourceType``."""

from typing import Literal, TypeAlias, cast

ResourceType: TypeAlias = Literal[
    "Agreement",
    "AgreementRequest",
    "AgreementProposal",
    "Charge",
    "PaymentRequest",
    "Invoice",
    "AgreementCancellationRequest",
    "BillingAdjustmentRequest",
    "AgreementApproval",
    "AgreementRequestApprovalPlan",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> ResourceType:
    return cast(ResourceType, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ResourceType:
    return cast(ResourceType, data)
