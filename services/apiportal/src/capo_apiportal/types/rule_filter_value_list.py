"""Generated from Smithy shape ``com.amazonaws.apiportal#RuleFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.rule_filter_value

RuleFilterValueList: TypeAlias = list[
    "capo_apiportal.types.rule_filter_value.RuleFilterValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RuleFilterValueList) -> list:
    return list(value)


def _deserialize_json(data: list) -> RuleFilterValueList:
    return [item for item in data if item is not None]
