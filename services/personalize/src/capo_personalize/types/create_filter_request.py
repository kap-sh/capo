"""Generated from Smithy shape ``com.amazonaws.personalize#CreateFilterRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.filter_expression
    import capo_personalize.types.name
    import capo_personalize.types.tags


class CreateFilterRequest(TypedDict, closed=True):
    name: "capo_personalize.types.name.Name"
    """<p>The name of the filter to create.</p>"""
    dataset_group_arn: "capo_personalize.types.arn.Arn"
    """<p>The ARN of the dataset group that the filter will belong to.</p>"""
    filter_expression: "capo_personalize.types.filter_expression.FilterExpression"
    """<p>The filter expression defines which items are included or excluded from recommendations. Filter expression must follow specific format rules. For information about filter expression structure and syntax, see <a href="https://docs.aws.amazon.com/personalize/latest/dg/filter-expressions.html">Filter expressions</a>.</p>"""
    tags: NotRequired["capo_personalize.types.tags.Tags"]
    """<p>A list of <a href="https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html">tags</a> to apply to the filter.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateFilterRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["datasetGroupArn"] = value["dataset_group_arn"]
    out["filterExpression"] = value["filter_expression"]
    if "tags" in value:
        import capo_personalize.types.tags

        out["tags"] = capo_personalize.types.tags._serialize_aws_json_1_1(value["tags"])
    return out


def _redact_sensitive(value: CreateFilterRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "filter_expression" in value:
        out["filter_expression"] = "*** Sensitive Data Redacted ***"
    if "tags" in value:
        import capo_personalize.types.tags

        out["tags"] = capo_personalize.types.tags._redact_sensitive(value["tags"])
    return out
