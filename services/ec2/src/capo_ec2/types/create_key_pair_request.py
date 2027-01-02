"""Generated from Smithy shape ``com.amazonaws.ec2#CreateKeyPairRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.key_format
    import capo_ec2.types.key_type
    import capo_ec2.types.string
    import capo_ec2.types.tag_specification_list


class CreateKeyPairRequest(TypedDict, closed=True):
    key_name: NotRequired["capo_ec2.types.string.String"]
    """<p>A unique name for the key pair.</p> <p>Constraints: Up to 255 ASCII characters</p>"""
    key_type: NotRequired["capo_ec2.types.key_type.KeyType"]
    """<p>The type of key pair. Note that ED25519 keys are not supported for Windows instances.</p> <p>Default: <code>rsa</code> </p>"""
    tag_specifications: NotRequired[
        "capo_ec2.types.tag_specification_list.TagSpecificationList"
    ]
    """<p>The tags to apply to the new key pair.</p>"""
    key_format: NotRequired["capo_ec2.types.key_format.KeyFormat"]
    """<p>The format of the key pair.</p> <p>Default: <code>pem</code> </p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateKeyPairRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "key_name" in value:
        pairs.append((f"{key_prefix}KeyName", str(value["key_name"])))
    if "key_type" in value:
        import capo_ec2.types.key_type

        capo_ec2.types.key_type._serialize_ec2_query(
            value["key_type"], pairs, f"{key_prefix}KeyType"
        )
    if "tag_specifications" in value:
        import capo_ec2.types.tag_specification_list

        capo_ec2.types.tag_specification_list._serialize_ec2_query(
            value["tag_specifications"], pairs, f"{key_prefix}TagSpecification"
        )
    if "key_format" in value:
        import capo_ec2.types.key_format

        capo_ec2.types.key_format._serialize_ec2_query(
            value["key_format"], pairs, f"{key_prefix}KeyFormat"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
