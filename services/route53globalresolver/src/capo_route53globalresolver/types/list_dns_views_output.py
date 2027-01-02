"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#ListDNSViewsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53globalresolver.types.dns_views


class ListDNSViewsOutput(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>A pagination token used for large sets of results that can't be returned in a single response. Provide this token in the next call to get the results not returned in this call.</p>"""
    dns_views: "capo_route53globalresolver.types.dns_views.DNSViews"
    """<p>An array of information about the DNS views, such as whether DNSSEC is enabled and the creation time.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDNSViewsOutput:
    out: ListDNSViewsOutput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("dnsViews") is not None:
        import capo_route53globalresolver.types.dns_views

        out["dns_views"] = capo_route53globalresolver.types.dns_views._deserialize_json(
            data["dnsViews"]
        )
    else:
        out["dns_views"] = []
    return out
