"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeAccountAttributesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.account_attribute_name_string_list
    import capo_ec2.types.boolean


class DescribeAccountAttributesRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    attribute_names: NotRequired[
        "capo_ec2.types.account_attribute_name_string_list.AccountAttributeNameStringList"
    ]
    """<p>The account attribute names.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribeAccountAttributesRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "attribute_names" in value:
        import capo_ec2.types.account_attribute_name_string_list

        capo_ec2.types.account_attribute_name_string_list._serialize_ec2_query(
            value["attribute_names"], pairs, f"{key_prefix}AttributeName"
        )
