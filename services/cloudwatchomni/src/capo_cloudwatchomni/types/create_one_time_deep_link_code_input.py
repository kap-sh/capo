"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CreateOneTimeDeepLinkCodeInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.domain_id


class CreateOneTimeDeepLinkCodeInput(TypedDict, closed=True):
    domain_id: "capo_cloudwatchomni.types.domain_id.DomainId"
    """The ID of the domain to generate the code for."""
    ttl_seconds: NotRequired["int"]
    """How long the code remains valid, in seconds. Defaults to 300."""
    redirect_url: NotRequired["str"]
    """The URL to redirect to after the deep-link code is used. Must be an HTTPS URL in the domain with a path of /auth/callback, and cannot include a query string or fragment. If omitted, no redirect is applied."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateOneTimeDeepLinkCodeInput) -> dict:
    out: dict = {}
    out["domainId"] = value["domain_id"]
    if "ttl_seconds" in value:
        out["ttlSeconds"] = value["ttl_seconds"]
    if "redirect_url" in value:
        out["redirectUrl"] = value["redirect_url"]
    return out
