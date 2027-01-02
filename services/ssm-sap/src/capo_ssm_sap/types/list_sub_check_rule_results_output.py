"""Generated from Smithy shape ``com.amazonaws.ssmsap#ListSubCheckRuleResultsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.next_token
    import capo_ssm_sap.types.rule_result_list


class ListSubCheckRuleResultsOutput(TypedDict, closed=True):
    rule_results: NotRequired["capo_ssm_sap.types.rule_result_list.RuleResultList"]
    """<p>The rule results of a sub-check belonging to a configuration check operation.</p>"""
    next_token: NotRequired["capo_ssm_sap.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSubCheckRuleResultsOutput:
    out: ListSubCheckRuleResultsOutput = {}  # type: ignore[typeddict-item]
    if data.get("RuleResults") is not None:
        import capo_ssm_sap.types.rule_result_list

        out["rule_results"] = capo_ssm_sap.types.rule_result_list._deserialize_json(
            data["RuleResults"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
