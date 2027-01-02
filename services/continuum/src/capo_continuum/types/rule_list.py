"""Generated from Smithy shape ``com.amazonaws.continuum#RuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.rule

RuleList: TypeAlias = list["capo_continuum.types.rule.Rule"]


# --- restJson1 ser/de ---
def _serialize_json(value: RuleList) -> list:
    import capo_continuum.types.rule

    out: list = []
    for item in value:
        out.append(capo_continuum.types.rule._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RuleList:
    import capo_continuum.types.rule

    out: RuleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_continuum.types.rule._deserialize_json(item))
    return out
