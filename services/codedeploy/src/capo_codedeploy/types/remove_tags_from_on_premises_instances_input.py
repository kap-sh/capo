"""Generated from Smithy shape ``com.amazonaws.codedeploy#RemoveTagsFromOnPremisesInstancesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.instance_name_list
    import capo_codedeploy.types.tag_list


class RemoveTagsFromOnPremisesInstancesInput(TypedDict, closed=True):
    tags: "capo_codedeploy.types.tag_list.TagList"
    """<p>The tag key-value pairs to remove from the on-premises instances.</p>"""
    instance_names: "capo_codedeploy.types.instance_name_list.InstanceNameList"
    """<p>The names of the on-premises instances from which to remove tags.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RemoveTagsFromOnPremisesInstancesInput) -> dict:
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
def _serialize_cbor(value: RemoveTagsFromOnPremisesInstancesInput) -> dict:
    out: dict = {}
    import capo_codedeploy.types.tag_list

    out["tags"] = capo_codedeploy.types.tag_list._serialize_cbor(value["tags"])
    import capo_codedeploy.types.instance_name_list

    out["instanceNames"] = capo_codedeploy.types.instance_name_list._serialize_cbor(
        value["instance_names"]
    )
    return out
