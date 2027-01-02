"""Generated from Smithy shape ``com.amazonaws.costexplorer#CostCategoryValues``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_category_name
    import capo_cost_explorer.types.match_options
    import capo_cost_explorer.types.values


class CostCategoryValues(TypedDict, closed=True):
    key: NotRequired["capo_cost_explorer.types.cost_category_name.CostCategoryName"]
    values: NotRequired["capo_cost_explorer.types.values.Values"]
    """<p>The specific value of the cost category.</p>"""
    match_options: NotRequired["capo_cost_explorer.types.match_options.MatchOptions"]
    """<p>The match options that you can use to filter your results. The supported values depend on the operation. Refer to the documentation for each specific API to see what is supported. For example, <code>GetCostAndUsage</code> supports the following values:</p> <ul> <li> <p> <code>EQUALS</code> - Matches values exactly.</p> </li> <li> <p> <code>ABSENT</code> - Matches costs that don't have a value for the key.</p> </li> <li> <p> <code>CASE_SENSITIVE</code> - Matches values with case sensitivity.</p> </li> </ul> <p>The default values for <code>MatchOptions</code> are <code>EQUALS</code> and <code>CASE_SENSITIVE</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CostCategoryValues) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "values" in value:
        import capo_cost_explorer.types.values

        out["Values"] = capo_cost_explorer.types.values._serialize_aws_json_1_1(
            value["values"]
        )
    if "match_options" in value:
        import capo_cost_explorer.types.match_options

        out["MatchOptions"] = (
            capo_cost_explorer.types.match_options._serialize_aws_json_1_1(
                value["match_options"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> CostCategoryValues:
    out: CostCategoryValues = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Values") is not None:
        import capo_cost_explorer.types.values

        out["values"] = capo_cost_explorer.types.values._deserialize_aws_json_1_1(
            data["Values"]
        )
    if data.get("MatchOptions") is not None:
        import capo_cost_explorer.types.match_options

        out["match_options"] = (
            capo_cost_explorer.types.match_options._deserialize_aws_json_1_1(
                data["MatchOptions"]
            )
        )
    return out
