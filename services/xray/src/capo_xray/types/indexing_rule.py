"""Generated from Smithy shape ``com.amazonaws.xray#IndexingRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.indexing_rule_value
    import capo_xray.types.rule_name
    import capo_xray.types.timestamp


class IndexingRule(TypedDict, closed=True):
    name: NotRequired["capo_xray.types.rule_name.RuleName"]
    """<p> The name of the indexing rule. </p>"""
    modified_at: NotRequired["capo_xray.types.timestamp.Timestamp"]
    """<p> Displays when the rule was last modified, in Unix time seconds. </p>"""
    rule: NotRequired["capo_xray.types.indexing_rule_value.IndexingRuleValue"]
    """<p> The indexing rule. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IndexingRule:
    out: IndexingRule = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ModifiedAt") is not None:
        import capo_xray.types.timestamp

        out["modified_at"] = capo_xray.types.timestamp._deserialize_json(
            data["ModifiedAt"]
        )
    if data.get("Rule") is not None:
        import capo_xray.types.indexing_rule_value

        out["rule"] = capo_xray.types.indexing_rule_value._deserialize_json(
            data["Rule"]
        )
    return out
