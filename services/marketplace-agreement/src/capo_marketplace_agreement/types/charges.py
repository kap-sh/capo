"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#Charges``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.charge

Charges: TypeAlias = list["capo_marketplace_agreement.types.charge.Charge"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> Charges:
    import capo_marketplace_agreement.types.charge

    out: Charges = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.charge._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Charges:
    import capo_marketplace_agreement.types.charge

    out: Charges = []
    for item in data:
        if item is None:
            continue
        out.append(capo_marketplace_agreement.types.charge._deserialize_cbor(item))
    return out
