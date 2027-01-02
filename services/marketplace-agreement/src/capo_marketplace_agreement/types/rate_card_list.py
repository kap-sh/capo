"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#RateCardList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.rate_card_item

RateCardList: TypeAlias = list[
    "capo_marketplace_agreement.types.rate_card_item.RateCardItem"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RateCardList:
    import capo_marketplace_agreement.types.rate_card_item

    out: RateCardList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.rate_card_item._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RateCardList:
    import capo_marketplace_agreement.types.rate_card_item

    out: RateCardList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.rate_card_item._deserialize_cbor(item)
        )
    return out
