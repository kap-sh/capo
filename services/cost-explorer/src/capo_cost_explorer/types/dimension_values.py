"""Generated from Smithy shape ``com.amazonaws.costexplorer#DimensionValues``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.dimension
    import capo_cost_explorer.types.match_options
    import capo_cost_explorer.types.values


class DimensionValues(TypedDict, closed=True):
    key: NotRequired["capo_cost_explorer.types.dimension.Dimension"]
    """<p>The names of the metadata types that you can use to filter and group your results. For example, <code>AZ</code> returns a list of Availability Zones.</p> <p>Not all dimensions are supported in each API. Refer to the documentation for each specific API to see what is supported.</p> <p> <code>LINKED_ACCOUNT_NAME</code> and <code>SERVICE_CODE</code> can only be used in <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_CostCategoryRule.html">CostCategoryRule</a>.</p> <p> <code>ANOMALY_TOTAL_IMPACT_ABSOLUTE</code> and <code>ANOMALY_TOTAL_IMPACT_PERCENTAGE</code> can only be used in <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_AnomalySubscription.html">AnomalySubscriptions</a>.</p> <p>Use <code>PRODUCT_ATTRIBUTE</code> only as the <code>Dimension</code> in <code>GetDimensionValues</code>. To filter or group by product attributes, use the <code>ProductAttributes</code> field of <code>Expression</code> or the <code>PRODUCT_ATTRIBUTE</code> group type.</p>"""
    values: NotRequired["capo_cost_explorer.types.values.Values"]
    """<p>The metadata values that you can use to filter and group your results. You can use <code>GetDimensionValues</code> to find specific values.</p>"""
    match_options: NotRequired["capo_cost_explorer.types.match_options.MatchOptions"]
    """<p>The match options that you can use to filter your results.</p> <p>The supported <code>MatchOptions</code> values depend on the operation. Refer to the documentation for each specific API to see what is supported. For example, for <code>Dimensions</code> filters, <code>GetCostAndUsage</code> supports only <code>EQUALS</code> and <code>CASE_SENSITIVE</code>. Other match options are supported only by specific operations, such as cost category rules and anomaly subscriptions.</p> <p>The default values for <code>MatchOptions</code> are <code>EQUALS</code> and <code>CASE_SENSITIVE</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DimensionValues) -> dict:
    out: dict = {}
    if "key" in value:
        import capo_cost_explorer.types.dimension

        out["Key"] = capo_cost_explorer.types.dimension._serialize_aws_json_1_1(
            value["key"]
        )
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


def _deserialize_aws_json_1_1(data: dict) -> DimensionValues:
    out: DimensionValues = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        import capo_cost_explorer.types.dimension

        out["key"] = capo_cost_explorer.types.dimension._deserialize_aws_json_1_1(
            data["Key"]
        )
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
