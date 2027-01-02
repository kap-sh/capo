"""Generated from Smithy shape ``com.amazonaws.ec2#ResetInstanceAttributeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.instance_attribute_name
    import capo_ec2.types.instance_id


class ResetInstanceAttributeRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    instance_id: NotRequired["capo_ec2.types.instance_id.InstanceId"]
    """<p>The ID of the instance.</p>"""
    attribute: NotRequired[
        "capo_ec2.types.instance_attribute_name.InstanceAttributeName"
    ]
    """<p>The attribute to reset.</p> <important> <p>You can only reset the following attributes: <code>kernel</code> | <code>ramdisk</code> | <code>sourceDestCheck</code>.</p> </important>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ResetInstanceAttributeRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "instance_id" in value:
        pairs.append((f"{key_prefix}InstanceId", str(value["instance_id"])))
    if "attribute" in value:
        import capo_ec2.types.instance_attribute_name

        capo_ec2.types.instance_attribute_name._serialize_ec2_query(
            value["attribute"], pairs, f"{key_prefix}Attribute"
        )
