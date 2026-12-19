"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#DiscountRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.discount_rule

DiscountRuleList: TypeAlias = list[
    "capo_marketplace_agreement.types.discount_rule.DiscountRule"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: DiscountRuleList) -> list:
    import capo_marketplace_agreement.types.discount_rule

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_agreement.types.discount_rule.serialize_aws_json_1_0(item)
        )
    return out


def deserialize_aws_json_1_0(data: list) -> DiscountRuleList:
    import capo_marketplace_agreement.types.discount_rule

    out: DiscountRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.discount_rule.deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DiscountRuleList) -> list:
    import capo_marketplace_agreement.types.discount_rule

    out: list = []
    for item in value:
        out.append(capo_marketplace_agreement.types.discount_rule.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> DiscountRuleList:
    import capo_marketplace_agreement.types.discount_rule

    out: DiscountRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.discount_rule.deserialize_cbor(item)
        )
    return out
