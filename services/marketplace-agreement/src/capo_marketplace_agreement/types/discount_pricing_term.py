"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#DiscountPricingTerm``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.discount_rule_list
    import capo_marketplace_agreement.types.term_id
    import capo_marketplace_agreement.types.unversioned_term_type


class DiscountPricingTerm(TypedDict, closed=True):
    type: "capo_marketplace_agreement.types.unversioned_term_type.UnversionedTermType"
    """<p>Type of the term.</p>"""
    id: NotRequired["capo_marketplace_agreement.types.term_id.TermId"]
    """<p>The unique identifier for the term.</p>"""
    discounts: NotRequired[
        "capo_marketplace_agreement.types.discount_rule_list.DiscountRuleList"
    ]
    """<p>The discount rules of the term. If more than one rule covers the same product and dimension pair, the largest discount percentage among them applies.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: DiscountPricingTerm) -> dict:
    out: dict = {}
    out["type"] = value["type"]
    if "id" in value:
        out["id"] = value["id"]
    if "discounts" in value:
        import capo_marketplace_agreement.types.discount_rule_list

        out["discounts"] = (
            capo_marketplace_agreement.types.discount_rule_list.serialize_aws_json_1_0(
                value["discounts"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> DiscountPricingTerm:
    out: DiscountPricingTerm = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    else:
        out["type"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("discounts") is not None:
        import capo_marketplace_agreement.types.discount_rule_list

        out["discounts"] = (
            capo_marketplace_agreement.types.discount_rule_list.deserialize_aws_json_1_0(
                data["discounts"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DiscountPricingTerm) -> dict:
    out: dict = {}
    out["type"] = value["type"]
    if "id" in value:
        out["id"] = value["id"]
    if "discounts" in value:
        import capo_marketplace_agreement.types.discount_rule_list

        out["discounts"] = (
            capo_marketplace_agreement.types.discount_rule_list.serialize_cbor(
                value["discounts"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> DiscountPricingTerm:
    out: DiscountPricingTerm = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    else:
        out["type"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("discounts") is not None:
        import capo_marketplace_agreement.types.discount_rule_list

        out["discounts"] = (
            capo_marketplace_agreement.types.discount_rule_list.deserialize_cbor(
                data["discounts"]
            )
        )
    return out
