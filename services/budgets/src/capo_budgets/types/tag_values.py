"""Generated from Smithy shape ``com.amazonaws.budgets#TagValues``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.match_options
    import capo_budgets.types.tag_key
    import capo_budgets.types.values


class TagValues(TypedDict, closed=True):
    key: NotRequired["capo_budgets.types.tag_key.TagKey"]
    """<p>The key for the tag.</p>"""
    values: NotRequired["capo_budgets.types.values.Values"]
    """<p>The specific value of the tag.</p>"""
    match_options: NotRequired["capo_budgets.types.match_options.MatchOptions"]
    """<p>The match options that you can use to filter your results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagValues) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "values" in value:
        import capo_budgets.types.values

        out["Values"] = capo_budgets.types.values._serialize_aws_json_1_1(
            value["values"]
        )
    if "match_options" in value:
        import capo_budgets.types.match_options

        out["MatchOptions"] = capo_budgets.types.match_options._serialize_aws_json_1_1(
            value["match_options"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> TagValues:
    out: TagValues = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Values") is not None:
        import capo_budgets.types.values

        out["values"] = capo_budgets.types.values._deserialize_aws_json_1_1(
            data["Values"]
        )
    if data.get("MatchOptions") is not None:
        import capo_budgets.types.match_options

        out["match_options"] = (
            capo_budgets.types.match_options._deserialize_aws_json_1_1(
                data["MatchOptions"]
            )
        )
    return out
