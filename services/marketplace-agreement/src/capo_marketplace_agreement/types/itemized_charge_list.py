"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#ItemizedChargeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.itemized_charge

ItemizedChargeList: TypeAlias = list[
    "capo_marketplace_agreement.types.itemized_charge.ItemizedCharge"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ItemizedChargeList:
    import capo_marketplace_agreement.types.itemized_charge

    out: ItemizedChargeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.itemized_charge._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ItemizedChargeList:
    import capo_marketplace_agreement.types.itemized_charge

    out: ItemizedChargeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.itemized_charge._deserialize_cbor(item)
        )
    return out
