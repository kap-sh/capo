"""Generated from Smithy shape ``com.amazonaws.xray#GetIndexingRulesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.indexing_rule_list
    import capo_xray.types.string


class GetIndexingRulesResult(TypedDict, closed=True):
    indexing_rules: NotRequired["capo_xray.types.indexing_rule_list.IndexingRuleList"]
    """<p> Retrieves all indexing rules.</p>"""
    next_token: NotRequired["capo_xray.types.string.String"]
    """<p> Specify the pagination token returned by a previous request to retrieve the next page of indexes. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetIndexingRulesResult:
    out: GetIndexingRulesResult = {}  # type: ignore[typeddict-item]
    if data.get("IndexingRules") is not None:
        import capo_xray.types.indexing_rule_list

        out["indexing_rules"] = capo_xray.types.indexing_rule_list._deserialize_json(
            data["IndexingRules"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
