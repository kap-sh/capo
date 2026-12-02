"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteSecondaryNetworkAclAssociationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.secondary_network_acl_association
    import capo_ec2.types.string


class DeleteSecondaryNetworkAclAssociationResult(TypedDict, closed=True):
    secondary_network_acl_association: NotRequired[
        "capo_ec2.types.secondary_network_acl_association.SecondaryNetworkAclAssociation"
    ]
    """<p>Information about the secondary network ACL association.</p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: DeleteSecondaryNetworkAclAssociationResult,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "secondary_network_acl_association" in value:
        import capo_ec2.types.secondary_network_acl_association

        capo_ec2.types.secondary_network_acl_association.serialize_ec2_query(
            value["secondary_network_acl_association"],
            pairs,
            f"{key_prefix}SecondaryNetworkAclAssociation",
        )
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))


def deserialize_ec2_query(el: Element) -> DeleteSecondaryNetworkAclAssociationResult:
    out: DeleteSecondaryNetworkAclAssociationResult = {}  # type: ignore[typeddict-item]
    child_secondary_network_acl_association = el.find("secondaryNetworkAclAssociation")
    if child_secondary_network_acl_association is not None:
        import capo_ec2.types.secondary_network_acl_association

        out["secondary_network_acl_association"] = (
            capo_ec2.types.secondary_network_acl_association.deserialize_ec2_query(
                child_secondary_network_acl_association
            )
        )
    child_client_token = el.find("clientToken")
    if child_client_token is not None:
        out["client_token"] = str(child_client_token.text or "")
    return out
