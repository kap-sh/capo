"""Generated from Smithy shape ``com.amazonaws.autoscalingplans#TagFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling_plans.types.tag_values
    import capo_auto_scaling_plans.types.xml_string_max_len128


class TagFilter(TypedDict, closed=True):
    key: NotRequired[
        "capo_auto_scaling_plans.types.xml_string_max_len128.XmlStringMaxLen128"
    ]
    """<p>The tag key.</p>"""
    values: NotRequired["capo_auto_scaling_plans.types.tag_values.TagValues"]
    """<p>The tag values (0 to 20).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagFilter) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "values" in value:
        import capo_auto_scaling_plans.types.tag_values

        out["Values"] = (
            capo_auto_scaling_plans.types.tag_values._serialize_aws_json_1_1(
                value["values"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> TagFilter:
    out: TagFilter = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Values") is not None:
        import capo_auto_scaling_plans.types.tag_values

        out["values"] = (
            capo_auto_scaling_plans.types.tag_values._deserialize_aws_json_1_1(
                data["Values"]
            )
        )
    return out
