"""Generated from Smithy shape ``com.amazonaws.ssm#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.resource_id
    import capo_ssm.types.resource_type_for_tagging


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_type: "capo_ssm.types.resource_type_for_tagging.ResourceTypeForTagging"
    """<p>Returns a list of tags for a specific resource type.</p>"""
    resource_id: "capo_ssm.types.resource_id.ResourceId"
    """<p>The resource ID for which you want to see a list of tags.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    import capo_ssm.types.resource_type_for_tagging

    out["ResourceType"] = (
        capo_ssm.types.resource_type_for_tagging._serialize_aws_json_1_1(
            value["resource_type"]
        )
    )
    out["ResourceId"] = value["resource_id"]
    return out
