"""Generated from Smithy shape ``com.amazonaws.codedeploy#AddTagsToOnPremisesInstancesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.instance_name_list
    import capo_codedeploy.types.tag_list


class AddTagsToOnPremisesInstancesInput(TypedDict, closed=True):
    tags: "capo_codedeploy.types.tag_list.TagList"
    """<p>The tag key-value pairs to add to the on-premises instances.</p> <p>Keys and values are both required. Keys cannot be null or empty strings. Value-only tags are not allowed.</p>"""
    instance_names: "capo_codedeploy.types.instance_name_list.InstanceNameList"
    """<p>The names of the on-premises instances to which to add tags.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AddTagsToOnPremisesInstancesInput) -> dict:
    out: dict = {}
    import capo_codedeploy.types.tag_list

    out["tags"] = capo_codedeploy.types.tag_list._serialize_aws_json_1_1(value["tags"])
    import capo_codedeploy.types.instance_name_list

    out["instanceNames"] = (
        capo_codedeploy.types.instance_name_list._serialize_aws_json_1_1(
            value["instance_names"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AddTagsToOnPremisesInstancesInput) -> dict:
    out: dict = {}
    import capo_codedeploy.types.tag_list

    out["tags"] = capo_codedeploy.types.tag_list._serialize_cbor(value["tags"])
    import capo_codedeploy.types.instance_name_list

    out["instanceNames"] = capo_codedeploy.types.instance_name_list._serialize_cbor(
        value["instance_names"]
    )
    return out
