"""Generated from Smithy shape ``com.amazonaws.continuum#RuleIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.rule_id

RuleIdList: TypeAlias = list["capo_continuum.types.rule_id.RuleId"]


# --- restJson1 ser/de ---
def _serialize_json(value: RuleIdList) -> list:
    return list(value)


def _deserialize_json(data: list) -> RuleIdList:
    return [item for item in data if item is not None]
