"""Generated from Smithy shape ``com.amazonaws.memorydb#CreateParameterGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.string
    import capo_memorydb.types.tag_list


class CreateParameterGroupRequest(TypedDict, closed=True):
    parameter_group_name: "capo_memorydb.types.string.String"
    """<p>The name of the parameter group.</p>"""
    family: "capo_memorydb.types.string.String"
    """<p>The name of the parameter group family that the parameter group can be used with.</p>"""
    description: NotRequired["capo_memorydb.types.string.String"]
    """<p>An optional description of the parameter group.</p>"""
    tags: NotRequired["capo_memorydb.types.tag_list.TagList"]
    """<p>A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateParameterGroupRequest) -> dict:
    out: dict = {}
    out["ParameterGroupName"] = value["parameter_group_name"]
    out["Family"] = value["family"]
    if "description" in value:
        out["Description"] = value["description"]
    if "tags" in value:
        import capo_memorydb.types.tag_list

        out["Tags"] = capo_memorydb.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateParameterGroupRequest) -> dict:
    out: dict = {}
    out["ParameterGroupName"] = value["parameter_group_name"]
    out["Family"] = value["family"]
    if "description" in value:
        out["Description"] = value["description"]
    if "tags" in value:
        import capo_memorydb.types.tag_list

        out["Tags"] = capo_memorydb.types.tag_list._serialize_cbor(value["tags"])
    return out
