"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeSecondaryNetworkAclsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.secondary_network_acl_list
    import capo_ec2.types.string


class DescribeSecondaryNetworkAclsResult(TypedDict, closed=True):
    secondary_network_acls: NotRequired[
        "capo_ec2.types.secondary_network_acl_list.SecondaryNetworkAclList"
    ]
    """<p>Information about the secondary network ACLs.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: DescribeSecondaryNetworkAclsResult, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "secondary_network_acls" in value:
        import capo_ec2.types.secondary_network_acl_list

        capo_ec2.types.secondary_network_acl_list.serialize_ec2_query(
            value["secondary_network_acls"],
            pairs,
            f"{key_prefix}SecondaryNetworkAclSet",
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))


def deserialize_ec2_query(el: Element) -> DescribeSecondaryNetworkAclsResult:
    out: DescribeSecondaryNetworkAclsResult = {}  # type: ignore[typeddict-item]
    child_secondary_network_acls = el.find("secondaryNetworkAclSet")
    if child_secondary_network_acls is not None:
        import capo_ec2.types.secondary_network_acl_list

        out["secondary_network_acls"] = (
            capo_ec2.types.secondary_network_acl_list.deserialize_ec2_query(
                child_secondary_network_acls
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
