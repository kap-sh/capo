"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2NetworkAclAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsEc2NetworkAclAssociation(TypedDict, closed=True):
    network_acl_association_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The identifier of the association between the network ACL and the subnet.</p>"""
    network_acl_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The identifier of the network ACL.</p>"""
    subnet_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The identifier of the subnet that is associated with the network ACL.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEc2NetworkAclAssociation) -> dict:
    out: dict = {}
    if "network_acl_association_id" in value:
        out["NetworkAclAssociationId"] = value["network_acl_association_id"]
    if "network_acl_id" in value:
        out["NetworkAclId"] = value["network_acl_id"]
    if "subnet_id" in value:
        out["SubnetId"] = value["subnet_id"]
    return out


def _deserialize_json(data: dict) -> AwsEc2NetworkAclAssociation:
    out: AwsEc2NetworkAclAssociation = {}  # type: ignore[typeddict-item]
    if data.get("NetworkAclAssociationId") is not None:
        out["network_acl_association_id"] = data["NetworkAclAssociationId"]
    if data.get("NetworkAclId") is not None:
        out["network_acl_id"] = data["NetworkAclId"]
    if data.get("SubnetId") is not None:
        out["subnet_id"] = data["SubnetId"]
    return out
