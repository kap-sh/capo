"""Generated from Smithy shape ``com.amazonaws.route53resolver#Filters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.filter

Filters: TypeAlias = list["capo_route53resolver.types.filter.Filter"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Filters) -> list:
    import capo_route53resolver.types.filter

    out: list = []
    for item in value:
        out.append(capo_route53resolver.types.filter._serialize_aws_json_1_1(item))
    return out
