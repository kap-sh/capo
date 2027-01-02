"""Generated from Smithy shape ``com.amazonaws.billing#Expression``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billing.types.cost_category_values
    import capo_billing.types.dimension_values
    import capo_billing.types.tag_values
    import capo_billing.types.time_range


class Expression(TypedDict, closed=True):
    dimensions: NotRequired["capo_billing.types.dimension_values.DimensionValues"]
    """<p> The specific <code>Dimension</code> to use for <code>Expression</code>. </p>"""
    tags: NotRequired["capo_billing.types.tag_values.TagValues"]
    """<p> The specific <code>Tag</code> to use for <code>Expression</code>. </p>"""
    cost_categories: NotRequired[
        "capo_billing.types.cost_category_values.CostCategoryValues"
    ]
    """<p> The filter that's based on <code>CostCategory</code> values. </p>"""
    time_range: NotRequired["capo_billing.types.time_range.TimeRange"]
    """<p> Specifies a time range filter for the billing view data. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Expression) -> dict:
    out: dict = {}
    if "dimensions" in value:
        import capo_billing.types.dimension_values

        out["dimensions"] = capo_billing.types.dimension_values._serialize_aws_json_1_0(
            value["dimensions"]
        )
    if "tags" in value:
        import capo_billing.types.tag_values

        out["tags"] = capo_billing.types.tag_values._serialize_aws_json_1_0(
            value["tags"]
        )
    if "cost_categories" in value:
        import capo_billing.types.cost_category_values

        out["costCategories"] = (
            capo_billing.types.cost_category_values._serialize_aws_json_1_0(
                value["cost_categories"]
            )
        )
    if "time_range" in value:
        import capo_billing.types.time_range

        out["timeRange"] = capo_billing.types.time_range._serialize_aws_json_1_0(
            value["time_range"]
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> Expression:
    out: Expression = {}  # type: ignore[typeddict-item]
    if data.get("dimensions") is not None:
        import capo_billing.types.dimension_values

        out["dimensions"] = (
            capo_billing.types.dimension_values._deserialize_aws_json_1_0(
                data["dimensions"]
            )
        )
    if data.get("tags") is not None:
        import capo_billing.types.tag_values

        out["tags"] = capo_billing.types.tag_values._deserialize_aws_json_1_0(
            data["tags"]
        )
    if data.get("costCategories") is not None:
        import capo_billing.types.cost_category_values

        out["cost_categories"] = (
            capo_billing.types.cost_category_values._deserialize_aws_json_1_0(
                data["costCategories"]
            )
        )
    if data.get("timeRange") is not None:
        import capo_billing.types.time_range

        out["time_range"] = capo_billing.types.time_range._deserialize_aws_json_1_0(
            data["timeRange"]
        )
    return out
