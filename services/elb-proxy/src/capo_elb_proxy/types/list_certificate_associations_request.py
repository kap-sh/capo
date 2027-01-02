"""Generated from Smithy shape ``com.amazonaws.elbproxy#ListCertificateAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.next_token
    import capo_elb_proxy.types.proxy_identifier


class ListCertificateAssociationsRequest(TypedDict, closed=True):
    proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier"
    """The Amazon Resource Name (ARN) of the proxy."""
    max_results: NotRequired["int"]
    """The maximum number of results to return."""
    next_token: NotRequired["capo_elb_proxy.types.next_token.NextToken"]
    """A pagination token for the next page of results."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListCertificateAssociationsRequest) -> dict:
    out: dict = {}
    out["proxyIdentifier"] = value["proxy_identifier"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
