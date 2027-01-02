"""Generated from Smithy shape ``com.amazonaws.fms#PutResourceSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.resource_set
    import capo_fms.types.tag_list


class PutResourceSetRequest(TypedDict, closed=True):
    resource_set: "capo_fms.types.resource_set.ResourceSet"
    """<p>Details about the resource set to be created or updated.></p>"""
    tag_list: NotRequired["capo_fms.types.tag_list.TagList"]
    """<p>Retrieves the tags associated with the specified resource set. Tags are key:value pairs that you can use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services resource, up to 50 tags for a resource.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutResourceSetRequest) -> dict:
    out: dict = {}
    import capo_fms.types.resource_set

    out["ResourceSet"] = capo_fms.types.resource_set._serialize_aws_json_1_1(
        value["resource_set"]
    )
    if "tag_list" in value:
        import capo_fms.types.tag_list

        out["TagList"] = capo_fms.types.tag_list._serialize_aws_json_1_1(
            value["tag_list"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PutResourceSetRequest) -> dict:
    out: dict = {}
    import capo_fms.types.resource_set

    out["ResourceSet"] = capo_fms.types.resource_set._serialize_cbor(
        value["resource_set"]
    )
    if "tag_list" in value:
        import capo_fms.types.tag_list

        out["TagList"] = capo_fms.types.tag_list._serialize_cbor(value["tag_list"])
    return out
