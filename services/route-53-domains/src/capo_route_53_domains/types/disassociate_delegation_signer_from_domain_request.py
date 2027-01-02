"""Generated from Smithy shape ``com.amazonaws.route53domains#DisassociateDelegationSignerFromDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.domain_name
    import capo_route_53_domains.types.string


class DisassociateDelegationSignerFromDomainRequest(TypedDict, closed=True):
    domain_name: "capo_route_53_domains.types.domain_name.DomainName"
    """<p>Name of the domain.</p>"""
    id: "capo_route_53_domains.types.string.String"
    """<p>An internal identification number assigned to each DS record after it’s created. You can retrieve it as part of DNSSEC information returned by <a href="https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetDomainDetail.html">GetDomainDetail</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: DisassociateDelegationSignerFromDomainRequest,
) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    out["Id"] = value["id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DisassociateDelegationSignerFromDomainRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    out["Id"] = value["id"]
    return out
