"""Generated from Smithy shape ``com.amazonaws.route53resolver#OutpostResolverList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.outpost_resolver

OutpostResolverList: TypeAlias = list[
    "capo_route53resolver.types.outpost_resolver.OutpostResolver"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OutpostResolverList:
    import capo_route53resolver.types.outpost_resolver

    out: OutpostResolverList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53resolver.types.outpost_resolver._deserialize_aws_json_1_1(item)
        )
    return out
