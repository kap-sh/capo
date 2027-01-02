"""Generated from Smithy shape ``com.amazonaws.glue#ListDataQualityRulesetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_quality_ruleset_list
    import capo_glue.types.pagination_token


class ListDataQualityRulesetsResponse(TypedDict, closed=True):
    rulesets: NotRequired[
        "capo_glue.types.data_quality_ruleset_list.DataQualityRulesetList"
    ]
    """<p>A paginated list of rulesets for the specified list of Glue tables.</p>"""
    next_token: NotRequired["capo_glue.types.pagination_token.PaginationToken"]
    """<p>A pagination token, if more results are available.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDataQualityRulesetsResponse:
    out: ListDataQualityRulesetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Rulesets") is not None:
        import capo_glue.types.data_quality_ruleset_list

        out["rulesets"] = (
            capo_glue.types.data_quality_ruleset_list._deserialize_aws_json_1_1(
                data["Rulesets"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
