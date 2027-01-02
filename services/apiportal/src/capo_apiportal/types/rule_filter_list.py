"""Generated from Smithy shape ``com.amazonaws.apiportal#RuleFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.rule_filter

RuleFilterList: TypeAlias = list["capo_apiportal.types.rule_filter.RuleFilter"]


# --- restJson1 ser/de ---
def _serialize_json(value: RuleFilterList) -> list:
    import capo_apiportal.types.rule_filter

    out: list = []
    for item in value:
        out.append(capo_apiportal.types.rule_filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RuleFilterList:
    import capo_apiportal.types.rule_filter

    out: RuleFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apiportal.types.rule_filter._deserialize_json(item))
    return out
