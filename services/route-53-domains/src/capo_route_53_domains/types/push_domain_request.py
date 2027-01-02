"""Generated from Smithy shape ``com.amazonaws.route53domains#PushDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.domain_name
    import capo_route_53_domains.types.label


class PushDomainRequest(TypedDict, closed=True):
    domain_name: "capo_route_53_domains.types.domain_name.DomainName"
    """<p> Name of the domain. </p>"""
    target: "capo_route_53_domains.types.label.Label"
    """<p> New IPS tag for the domain. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PushDomainRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    out["Target"] = value["target"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PushDomainRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    out["Target"] = value["target"]
    return out
