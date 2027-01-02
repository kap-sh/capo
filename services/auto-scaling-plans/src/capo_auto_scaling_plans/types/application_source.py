"""Generated from Smithy shape ``com.amazonaws.autoscalingplans#ApplicationSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling_plans.types.tag_filters
    import capo_auto_scaling_plans.types.xml_string


class ApplicationSource(TypedDict, closed=True):
    cloud_formation_stack_arn: NotRequired[
        "capo_auto_scaling_plans.types.xml_string.XmlString"
    ]
    """<p>The Amazon Resource Name (ARN) of a AWS CloudFormation stack.</p>"""
    tag_filters: NotRequired["capo_auto_scaling_plans.types.tag_filters.TagFilters"]
    """<p>A set of tags (up to 50).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApplicationSource) -> dict:
    out: dict = {}
    if "cloud_formation_stack_arn" in value:
        out["CloudFormationStackARN"] = value["cloud_formation_stack_arn"]
    if "tag_filters" in value:
        import capo_auto_scaling_plans.types.tag_filters

        out["TagFilters"] = (
            capo_auto_scaling_plans.types.tag_filters._serialize_aws_json_1_1(
                value["tag_filters"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ApplicationSource:
    out: ApplicationSource = {}  # type: ignore[typeddict-item]
    if data.get("CloudFormationStackARN") is not None:
        out["cloud_formation_stack_arn"] = data["CloudFormationStackARN"]
    if data.get("TagFilters") is not None:
        import capo_auto_scaling_plans.types.tag_filters

        out["tag_filters"] = (
            capo_auto_scaling_plans.types.tag_filters._deserialize_aws_json_1_1(
                data["TagFilters"]
            )
        )
    return out
