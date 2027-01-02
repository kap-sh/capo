"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#DNSViews``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53globalresolver.types.dns_view_summary

DNSViews: TypeAlias = list[
    "capo_route53globalresolver.types.dns_view_summary.DNSViewSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DNSViews:
    import capo_route53globalresolver.types.dns_view_summary

    out: DNSViews = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53globalresolver.types.dns_view_summary._deserialize_json(item)
        )
    return out
