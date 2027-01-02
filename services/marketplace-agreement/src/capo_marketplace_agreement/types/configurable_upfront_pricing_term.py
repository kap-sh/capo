"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#ConfigurableUpfrontPricingTerm``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.configurable_upfront_pricing_term_configuration
    import capo_marketplace_agreement.types.configurable_upfront_rate_card_list
    import capo_marketplace_agreement.types.currency_code
    import capo_marketplace_agreement.types.term_id
    import capo_marketplace_agreement.types.unversioned_term_type


class ConfigurableUpfrontPricingTerm(TypedDict, closed=True):
    type: NotRequired[
        "capo_marketplace_agreement.types.unversioned_term_type.UnversionedTermType"
    ]
    """<p>Category of the term.</p>"""
    id: NotRequired["capo_marketplace_agreement.types.term_id.TermId"]
    """<p>The unique identifier of the term.</p>"""
    currency_code: NotRequired[
        "capo_marketplace_agreement.types.currency_code.CurrencyCode"
    ]
    """<p>Defines the currency for the prices mentioned in the term.</p>"""
    rate_cards: NotRequired[
        "capo_marketplace_agreement.types.configurable_upfront_rate_card_list.ConfigurableUpfrontRateCardList"
    ]
    """<p>A rate card defines the per unit rates for product dimensions.</p>"""
    configuration: NotRequired[
        "capo_marketplace_agreement.types.configurable_upfront_pricing_term_configuration.ConfigurableUpfrontPricingTermConfiguration"
    ]
    """<p>Additional parameters specified by the acceptor while accepting the term.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ConfigurableUpfrontPricingTerm:
    out: ConfigurableUpfrontPricingTerm = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("currencyCode") is not None:
        out["currency_code"] = data["currencyCode"]
    if data.get("rateCards") is not None:
        import capo_marketplace_agreement.types.configurable_upfront_rate_card_list

        out["rate_cards"] = (
            capo_marketplace_agreement.types.configurable_upfront_rate_card_list._deserialize_aws_json_1_0(
                data["rateCards"]
            )
        )
    if data.get("configuration") is not None:
        import capo_marketplace_agreement.types.configurable_upfront_pricing_term_configuration

        out["configuration"] = (
            capo_marketplace_agreement.types.configurable_upfront_pricing_term_configuration._deserialize_aws_json_1_0(
                data["configuration"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ConfigurableUpfrontPricingTerm:
    out: ConfigurableUpfrontPricingTerm = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("currencyCode") is not None:
        out["currency_code"] = data["currencyCode"]
    if data.get("rateCards") is not None:
        import capo_marketplace_agreement.types.configurable_upfront_rate_card_list

        out["rate_cards"] = (
            capo_marketplace_agreement.types.configurable_upfront_rate_card_list._deserialize_cbor(
                data["rateCards"]
            )
        )
    if data.get("configuration") is not None:
        import capo_marketplace_agreement.types.configurable_upfront_pricing_term_configuration

        out["configuration"] = (
            capo_marketplace_agreement.types.configurable_upfront_pricing_term_configuration._deserialize_cbor(
                data["configuration"]
            )
        )
    return out
