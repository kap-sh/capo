"""Generated from Smithy shape ``com.amazonaws.memorydb#CreateSubnetGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.string
    import capo_memorydb.types.subnet_identifier_list
    import capo_memorydb.types.tag_list


class CreateSubnetGroupRequest(TypedDict, closed=True):
    subnet_group_name: "capo_memorydb.types.string.String"
    """<p>The name of the subnet group.</p>"""
    description: NotRequired["capo_memorydb.types.string.String"]
    """<p>A description for the subnet group.</p>"""
    subnet_ids: "capo_memorydb.types.subnet_identifier_list.SubnetIdentifierList"
    """<p>A list of VPC subnet IDs for the subnet group.</p>"""
    tags: NotRequired["capo_memorydb.types.tag_list.TagList"]
    """<p>A list of tags to be added to this resource. A tag is a key-value pair. A tag key must be accompanied by a tag value, although null is accepted.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateSubnetGroupRequest) -> dict:
    out: dict = {}
    out["SubnetGroupName"] = value["subnet_group_name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_memorydb.types.subnet_identifier_list

    out["SubnetIds"] = (
        capo_memorydb.types.subnet_identifier_list._serialize_aws_json_1_1(
            value["subnet_ids"]
        )
    )
    if "tags" in value:
        import capo_memorydb.types.tag_list

        out["Tags"] = capo_memorydb.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateSubnetGroupRequest) -> dict:
    out: dict = {}
    out["SubnetGroupName"] = value["subnet_group_name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_memorydb.types.subnet_identifier_list

    out["SubnetIds"] = capo_memorydb.types.subnet_identifier_list._serialize_cbor(
        value["subnet_ids"]
    )
    if "tags" in value:
        import capo_memorydb.types.tag_list

        out["Tags"] = capo_memorydb.types.tag_list._serialize_cbor(value["tags"])
    return out
