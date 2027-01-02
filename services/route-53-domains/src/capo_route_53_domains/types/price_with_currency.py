"""Generated from Smithy shape ``com.amazonaws.route53domains#PriceWithCurrency``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.currency
    import capo_route_53_domains.types.price
    import capo_route_53_domains.types.price_type


class PriceWithCurrency(TypedDict, closed=True):
    price: "capo_route_53_domains.types.price.Price"
    """<p>The price of a domain, in a specific currency.</p>"""
    currency: "capo_route_53_domains.types.currency.Currency"
    """<p>The currency specifier.</p>"""
    price_type: NotRequired["capo_route_53_domains.types.price_type.PriceType"]
    """<p>Indicates whether the domain has standard or premium pricing. A value of <code>STANDARD</code> means the domain is priced at the regular rate for its TLD. A value of <code>REGISTRY_PREMIUM</code> means the domain has registry premium pricing, which may be different than the standard rate.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PriceWithCurrency:
    out: PriceWithCurrency = {}  # type: ignore[typeddict-item]
    if data.get("Price") is not None:
        out["price"] = float(data["Price"])
    else:
        out["price"] = 0
    if data.get("Currency") is not None:
        out["currency"] = data["Currency"]
    else:
        out["currency"] = ""
    if data.get("PriceType") is not None:
        import capo_route_53_domains.types.price_type

        out["price_type"] = (
            capo_route_53_domains.types.price_type._deserialize_aws_json_1_1(
                data["PriceType"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> PriceWithCurrency:
    out: PriceWithCurrency = {}  # type: ignore[typeddict-item]
    if data.get("Price") is not None:
        out["price"] = float(data["Price"])
    else:
        out["price"] = 0
    if data.get("Currency") is not None:
        out["currency"] = data["Currency"]
    else:
        out["currency"] = ""
    if data.get("PriceType") is not None:
        import capo_route_53_domains.types.price_type

        out["price_type"] = capo_route_53_domains.types.price_type._deserialize_cbor(
            data["PriceType"]
        )
    return out
