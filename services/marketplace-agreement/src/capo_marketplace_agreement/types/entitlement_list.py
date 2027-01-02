"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#EntitlementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.entitlement

EntitlementList: TypeAlias = list[
    "capo_marketplace_agreement.types.entitlement.Entitlement"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EntitlementList:
    import capo_marketplace_agreement.types.entitlement

    out: EntitlementList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.entitlement._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EntitlementList:
    import capo_marketplace_agreement.types.entitlement

    out: EntitlementList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_marketplace_agreement.types.entitlement._deserialize_cbor(item))
    return out
