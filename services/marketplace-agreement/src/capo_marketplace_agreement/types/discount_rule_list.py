"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#DiscountRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.discount_rule

DiscountRuleList: TypeAlias = list[
    "capo_marketplace_agreement.types.discount_rule.DiscountRule"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DiscountRuleList:
    import capo_marketplace_agreement.types.discount_rule

    out: DiscountRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.discount_rule._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DiscountRuleList:
    import capo_marketplace_agreement.types.discount_rule

    out: DiscountRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.discount_rule._deserialize_cbor(item)
        )
    return out
