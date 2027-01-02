"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#HostedZoneAssociations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53globalresolver.types.hosted_zone_association_summary

HostedZoneAssociations: TypeAlias = list[
    "capo_route53globalresolver.types.hosted_zone_association_summary.HostedZoneAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HostedZoneAssociations:
    import capo_route53globalresolver.types.hosted_zone_association_summary

    out: HostedZoneAssociations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53globalresolver.types.hosted_zone_association_summary._deserialize_json(
                item
            )
        )
    return out
