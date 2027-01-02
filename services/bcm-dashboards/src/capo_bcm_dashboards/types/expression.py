"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#Expression``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_dashboards.types.cost_category_values
    import capo_bcm_dashboards.types.dimension_values
    import capo_bcm_dashboards.types.expression
    import capo_bcm_dashboards.types.expressions
    import capo_bcm_dashboards.types.tag_values

Expression = TypedDict(
    "Expression",
    {
        "or": NotRequired["capo_bcm_dashboards.types.expressions.Expressions"],
        "and": NotRequired["capo_bcm_dashboards.types.expressions.Expressions"],
        "not": NotRequired["capo_bcm_dashboards.types.expression.Expression"],
        "dimensions": NotRequired[
            "capo_bcm_dashboards.types.dimension_values.DimensionValues"
        ],
        "tags": NotRequired["capo_bcm_dashboards.types.tag_values.TagValues"],
        "cost_categories": NotRequired[
            "capo_bcm_dashboards.types.cost_category_values.CostCategoryValues"
        ],
    },
    closed=True,
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Expression) -> dict:
    out: dict = {}
    if "or" in value:
        import capo_bcm_dashboards.types.expressions

        out["or"] = capo_bcm_dashboards.types.expressions._serialize_aws_json_1_0(
            value["or"]
        )
    if "and" in value:
        import capo_bcm_dashboards.types.expressions

        out["and"] = capo_bcm_dashboards.types.expressions._serialize_aws_json_1_0(
            value["and"]
        )
    if "not" in value:
        import capo_bcm_dashboards.types.expression

        out["not"] = capo_bcm_dashboards.types.expression._serialize_aws_json_1_0(
            value["not"]
        )
    if "dimensions" in value:
        import capo_bcm_dashboards.types.dimension_values

        out["dimensions"] = (
            capo_bcm_dashboards.types.dimension_values._serialize_aws_json_1_0(
                value["dimensions"]
            )
        )
    if "tags" in value:
        import capo_bcm_dashboards.types.tag_values

        out["tags"] = capo_bcm_dashboards.types.tag_values._serialize_aws_json_1_0(
            value["tags"]
        )
    if "cost_categories" in value:
        import capo_bcm_dashboards.types.cost_category_values

        out["costCategories"] = (
            capo_bcm_dashboards.types.cost_category_values._serialize_aws_json_1_0(
                value["cost_categories"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> Expression:
    out: Expression = {}  # type: ignore[typeddict-item]
    if data.get("or") is not None:
        import capo_bcm_dashboards.types.expressions

        out["or"] = capo_bcm_dashboards.types.expressions._deserialize_aws_json_1_0(
            data["or"]
        )
    if data.get("and") is not None:
        import capo_bcm_dashboards.types.expressions

        out["and"] = capo_bcm_dashboards.types.expressions._deserialize_aws_json_1_0(
            data["and"]
        )
    if data.get("not") is not None:
        import capo_bcm_dashboards.types.expression

        out["not"] = capo_bcm_dashboards.types.expression._deserialize_aws_json_1_0(
            data["not"]
        )
    if data.get("dimensions") is not None:
        import capo_bcm_dashboards.types.dimension_values

        out["dimensions"] = (
            capo_bcm_dashboards.types.dimension_values._deserialize_aws_json_1_0(
                data["dimensions"]
            )
        )
    if data.get("tags") is not None:
        import capo_bcm_dashboards.types.tag_values

        out["tags"] = capo_bcm_dashboards.types.tag_values._deserialize_aws_json_1_0(
            data["tags"]
        )
    if data.get("costCategories") is not None:
        import capo_bcm_dashboards.types.cost_category_values

        out["cost_categories"] = (
            capo_bcm_dashboards.types.cost_category_values._deserialize_aws_json_1_0(
                data["costCategories"]
            )
        )
    return out
