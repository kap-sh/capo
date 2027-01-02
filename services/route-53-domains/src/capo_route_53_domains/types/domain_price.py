"""Generated from Smithy shape ``com.amazonaws.route53domains#DomainPrice``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.domain_price_name
    import capo_route_53_domains.types.price_with_currency


class DomainPrice(TypedDict, closed=True):
    name: NotRequired["capo_route_53_domains.types.domain_price_name.DomainPriceName"]
    """<p>The TLD or domain name that the prices apply to.</p>"""
    registration_price: NotRequired[
        "capo_route_53_domains.types.price_with_currency.PriceWithCurrency"
    ]
    """<p>The price for domain registration with Route 53.</p>"""
    transfer_price: NotRequired[
        "capo_route_53_domains.types.price_with_currency.PriceWithCurrency"
    ]
    """<p>The price for transferring the domain registration to Route 53.</p>"""
    renewal_price: NotRequired[
        "capo_route_53_domains.types.price_with_currency.PriceWithCurrency"
    ]
    """<p>The price for renewing domain registration with Route 53.</p>"""
    change_ownership_price: NotRequired[
        "capo_route_53_domains.types.price_with_currency.PriceWithCurrency"
    ]
    """<p>The price for changing domain ownership.</p>"""
    restoration_price: NotRequired[
        "capo_route_53_domains.types.price_with_currency.PriceWithCurrency"
    ]
    """<p>The price for restoring the domain with Route 53.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DomainPrice:
    out: DomainPrice = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("RegistrationPrice") is not None:
        import capo_route_53_domains.types.price_with_currency

        out["registration_price"] = (
            capo_route_53_domains.types.price_with_currency._deserialize_aws_json_1_1(
                data["RegistrationPrice"]
            )
        )
    if data.get("TransferPrice") is not None:
        import capo_route_53_domains.types.price_with_currency

        out["transfer_price"] = (
            capo_route_53_domains.types.price_with_currency._deserialize_aws_json_1_1(
                data["TransferPrice"]
            )
        )
    if data.get("RenewalPrice") is not None:
        import capo_route_53_domains.types.price_with_currency

        out["renewal_price"] = (
            capo_route_53_domains.types.price_with_currency._deserialize_aws_json_1_1(
                data["RenewalPrice"]
            )
        )
    if data.get("ChangeOwnershipPrice") is not None:
        import capo_route_53_domains.types.price_with_currency

        out["change_ownership_price"] = (
            capo_route_53_domains.types.price_with_currency._deserialize_aws_json_1_1(
                data["ChangeOwnershipPrice"]
            )
        )
    if data.get("RestorationPrice") is not None:
        import capo_route_53_domains.types.price_with_currency

        out["restoration_price"] = (
            capo_route_53_domains.types.price_with_currency._deserialize_aws_json_1_1(
                data["RestorationPrice"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DomainPrice:
    out: DomainPrice = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("RegistrationPrice") is not None:
        import capo_route_53_domains.types.price_with_currency

        out["registration_price"] = (
            capo_route_53_domains.types.price_with_currency._deserialize_cbor(
                data["RegistrationPrice"]
            )
        )
    if data.get("TransferPrice") is not None:
        import capo_route_53_domains.types.price_with_currency

        out["transfer_price"] = (
            capo_route_53_domains.types.price_with_currency._deserialize_cbor(
                data["TransferPrice"]
            )
        )
    if data.get("RenewalPrice") is not None:
        import capo_route_53_domains.types.price_with_currency

        out["renewal_price"] = (
            capo_route_53_domains.types.price_with_currency._deserialize_cbor(
                data["RenewalPrice"]
            )
        )
    if data.get("ChangeOwnershipPrice") is not None:
        import capo_route_53_domains.types.price_with_currency

        out["change_ownership_price"] = (
            capo_route_53_domains.types.price_with_currency._deserialize_cbor(
                data["ChangeOwnershipPrice"]
            )
        )
    if data.get("RestorationPrice") is not None:
        import capo_route_53_domains.types.price_with_currency

        out["restoration_price"] = (
            capo_route_53_domains.types.price_with_currency._deserialize_cbor(
                data["RestorationPrice"]
            )
        )
    return out
