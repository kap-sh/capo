"""Generated from Smithy shape ``com.amazonaws.databrew#RulesetItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_databrew.types.ruleset_item

RulesetItemList: TypeAlias = list["capo_databrew.types.ruleset_item.RulesetItem"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RulesetItemList:
    import capo_databrew.types.ruleset_item

    out: RulesetItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_databrew.types.ruleset_item._deserialize_json(item))
    return out
