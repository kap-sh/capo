"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#GrantList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.grant_item

GrantList: TypeAlias = list["capo_marketplace_agreement.types.grant_item.GrantItem"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> GrantList:
    import capo_marketplace_agreement.types.grant_item

    out: GrantList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.grant_item._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> GrantList:
    import capo_marketplace_agreement.types.grant_item

    out: GrantList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_marketplace_agreement.types.grant_item._deserialize_cbor(item))
    return out
