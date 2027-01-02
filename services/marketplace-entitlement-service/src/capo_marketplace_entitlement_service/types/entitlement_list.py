"""Generated from Smithy shape ``com.amazonaws.marketplaceentitlementservice#EntitlementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_entitlement_service.types.entitlement

EntitlementList: TypeAlias = list[
    "capo_marketplace_entitlement_service.types.entitlement.Entitlement"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EntitlementList:
    import capo_marketplace_entitlement_service.types.entitlement

    out: EntitlementList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_entitlement_service.types.entitlement._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EntitlementList:
    import capo_marketplace_entitlement_service.types.entitlement

    out: EntitlementList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_entitlement_service.types.entitlement._deserialize_cbor(
                item
            )
        )
    return out
