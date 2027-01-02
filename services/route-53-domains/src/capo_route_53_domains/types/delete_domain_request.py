"""Generated from Smithy shape ``com.amazonaws.route53domains#DeleteDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route_53_domains.types.domain_name


class DeleteDomainRequest(TypedDict, closed=True):
    domain_name: "capo_route_53_domains.types.domain_name.DomainName"
    """<p>Name of the domain to be deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteDomainRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteDomainRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    return out
