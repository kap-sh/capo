"""Generated from Smithy shape ``com.amazonaws.quicksight#VpcIdRestrictionRuleMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.vpc_id
    import capo_quicksight.types.vpc_id_restriction_rule_description

VpcIdRestrictionRuleMap: TypeAlias = dict[
    "capo_quicksight.types.vpc_id.VpcId",
    "capo_quicksight.types.vpc_id_restriction_rule_description.VpcIdRestrictionRuleDescription",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: VpcIdRestrictionRuleMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> VpcIdRestrictionRuleMap:
    out: VpcIdRestrictionRuleMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
