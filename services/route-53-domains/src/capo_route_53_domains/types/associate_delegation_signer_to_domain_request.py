"""Generated from Smithy shape ``com.amazonaws.route53domains#AssociateDelegationSignerToDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.dnssec_signing_attributes
    import capo_route_53_domains.types.domain_name


class AssociateDelegationSignerToDomainRequest(TypedDict, closed=True):
    domain_name: "capo_route_53_domains.types.domain_name.DomainName"
    """<p>The name of the domain.</p>"""
    signing_attributes: (
        "capo_route_53_domains.types.dnssec_signing_attributes.DnssecSigningAttributes"
    )
    """<p>The information about a key, including the algorithm, public key-value, and flags.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssociateDelegationSignerToDomainRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    import capo_route_53_domains.types.dnssec_signing_attributes

    out["SigningAttributes"] = (
        capo_route_53_domains.types.dnssec_signing_attributes._serialize_aws_json_1_1(
            value["signing_attributes"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssociateDelegationSignerToDomainRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    import capo_route_53_domains.types.dnssec_signing_attributes

    out["SigningAttributes"] = (
        capo_route_53_domains.types.dnssec_signing_attributes._serialize_cbor(
            value["signing_attributes"]
        )
    )
    return out
