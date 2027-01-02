"""Generated from Smithy shape ``com.amazonaws.appstream#DisassociateApplicationFromEntitlementResult``."""

from typing_extensions import TypedDict


class DisassociateApplicationFromEntitlementResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DisassociateApplicationFromEntitlementResult:
    out: DisassociateApplicationFromEntitlementResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DisassociateApplicationFromEntitlementResult:
    out: DisassociateApplicationFromEntitlementResult = {}  # type: ignore[typeddict-item]
    return out
