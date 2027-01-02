"""Generated from Smithy shape ``com.amazonaws.quicksight#IpRestrictionRuleMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.cidr
    import capo_quicksight.types.ip_restriction_rule_description

IpRestrictionRuleMap: TypeAlias = dict[
    "capo_quicksight.types.cidr.CIDR",
    "capo_quicksight.types.ip_restriction_rule_description.IpRestrictionRuleDescription",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: IpRestrictionRuleMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> IpRestrictionRuleMap:
    out: IpRestrictionRuleMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
