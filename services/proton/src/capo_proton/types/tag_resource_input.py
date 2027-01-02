"""Generated from Smithy shape ``com.amazonaws.proton#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_proton.types.arn
    import capo_proton.types.tag_list


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_proton.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the Proton resource to apply customer tags to.</p>"""
    tags: "capo_proton.types.tag_list.TagList"
    """<p>A list of customer tags to apply to the Proton resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagResourceInput) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_proton.types.tag_list

    out["tags"] = capo_proton.types.tag_list._serialize_aws_json_1_0(value["tags"])
    return out
