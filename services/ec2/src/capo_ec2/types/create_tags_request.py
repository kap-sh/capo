"""Generated from Smithy shape ``com.amazonaws.ec2#CreateTagsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.resource_id_list
    import capo_ec2.types.tag_list


class CreateTagsRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    resources: NotRequired["capo_ec2.types.resource_id_list.ResourceIdList"]
    """<p>The IDs of the resources, separated by spaces.</p> <p>Constraints: Up to 1000 resource IDs. We recommend breaking up this request into smaller batches.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags. The <code>value</code> parameter is required, but if you don't want the tag to have a value, specify the parameter with no value, and we set the value to an empty string.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateTagsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "resources" in value:
        import capo_ec2.types.resource_id_list

        capo_ec2.types.resource_id_list._serialize_ec2_query(
            value["resources"], pairs, f"{key_prefix}ResourceId"
        )
    if "tags" in value:
        import capo_ec2.types.tag_list

        capo_ec2.types.tag_list._serialize_ec2_query(
            value["tags"], pairs, f"{key_prefix}Tag"
        )
