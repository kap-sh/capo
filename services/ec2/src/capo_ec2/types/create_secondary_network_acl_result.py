"""Generated from Smithy shape ``com.amazonaws.ec2#CreateSecondaryNetworkAclResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.secondary_network_acl
    import capo_ec2.types.string


class CreateSecondaryNetworkAclResult(TypedDict, closed=True):
    secondary_network_acl: NotRequired[
        "capo_ec2.types.secondary_network_acl.SecondaryNetworkAcl"
    ]
    """<p>Information about the secondary network ACL.</p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: CreateSecondaryNetworkAclResult, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "secondary_network_acl" in value:
        import capo_ec2.types.secondary_network_acl

        capo_ec2.types.secondary_network_acl.serialize_ec2_query(
            value["secondary_network_acl"], pairs, f"{key_prefix}SecondaryNetworkAcl"
        )
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))


def deserialize_ec2_query(el: Element) -> CreateSecondaryNetworkAclResult:
    out: CreateSecondaryNetworkAclResult = {}  # type: ignore[typeddict-item]
    child_secondary_network_acl = el.find("secondaryNetworkAcl")
    if child_secondary_network_acl is not None:
        import capo_ec2.types.secondary_network_acl

        out["secondary_network_acl"] = (
            capo_ec2.types.secondary_network_acl.deserialize_ec2_query(
                child_secondary_network_acl
            )
        )
    child_client_token = el.find("clientToken")
    if child_client_token is not None:
        out["client_token"] = str(child_client_token.text or "")
    return out
