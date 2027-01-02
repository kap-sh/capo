"""Generated from Smithy shape ``com.amazonaws.route53domains#DomainPriceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route_53_domains.types.domain_price

DomainPriceList: TypeAlias = list[
    "capo_route_53_domains.types.domain_price.DomainPrice"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DomainPriceList:
    import capo_route_53_domains.types.domain_price

    out: DomainPriceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route_53_domains.types.domain_price._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DomainPriceList:
    import capo_route_53_domains.types.domain_price

    out: DomainPriceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_route_53_domains.types.domain_price._deserialize_cbor(item))
    return out
