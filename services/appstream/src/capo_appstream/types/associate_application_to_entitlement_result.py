"""Generated from Smithy shape ``com.amazonaws.appstream#AssociateApplicationToEntitlementResult``."""

from typing_extensions import TypedDict


class AssociateApplicationToEntitlementResult(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssociateApplicationToEntitlementResult:
    out: AssociateApplicationToEntitlementResult = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AssociateApplicationToEntitlementResult:
    out: AssociateApplicationToEntitlementResult = {}  # type: ignore[typeddict-item]
    return out
