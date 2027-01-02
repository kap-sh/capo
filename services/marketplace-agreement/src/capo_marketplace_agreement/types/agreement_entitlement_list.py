"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#AgreementEntitlementList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.agreement_entitlement

AgreementEntitlementList: TypeAlias = list[
    "capo_marketplace_agreement.types.agreement_entitlement.AgreementEntitlement"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AgreementEntitlementList:
    import capo_marketplace_agreement.types.agreement_entitlement

    out: AgreementEntitlementList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.agreement_entitlement._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AgreementEntitlementList:
    import capo_marketplace_agreement.types.agreement_entitlement

    out: AgreementEntitlementList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.agreement_entitlement._deserialize_cbor(
                item
            )
        )
    return out


def _redact_sensitive(value: AgreementEntitlementList) -> list[Any]:
    import capo_marketplace_agreement.types.agreement_entitlement

    return [
        capo_marketplace_agreement.types.agreement_entitlement._redact_sensitive(item)
        for item in value
    ]
