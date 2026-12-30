"""Generated from Smithy shape ``com.amazonaws.xray#IndexingRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.indexing_rule

IndexingRuleList: TypeAlias = list["capo_xray.types.indexing_rule.IndexingRule"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> IndexingRuleList:
    import capo_xray.types.indexing_rule

    out: IndexingRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.indexing_rule.deserialize_json(item))
    return out
