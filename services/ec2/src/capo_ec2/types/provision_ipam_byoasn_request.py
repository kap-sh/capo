"""Generated from Smithy shape ``com.amazonaws.ec2#ProvisionIpamByoasnRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.asn_authorization_context
    import capo_ec2.types.boolean
    import capo_ec2.types.ipam_id
    import capo_ec2.types.string


class ProvisionIpamByoasnRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    ipam_id: NotRequired["capo_ec2.types.ipam_id.IpamId"]
    """<p>An IPAM ID.</p>"""
    asn: NotRequired["capo_ec2.types.string.String"]
    """<p>A public 2-byte or 4-byte ASN.</p>"""
    asn_authorization_context: NotRequired[
        "capo_ec2.types.asn_authorization_context.AsnAuthorizationContext"
    ]
    """<p>An ASN authorization context.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ProvisionIpamByoasnRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "ipam_id" in value:
        pairs.append((f"{key_prefix}IpamId", str(value["ipam_id"])))
    if "asn" in value:
        pairs.append((f"{key_prefix}Asn", str(value["asn"])))
    if "asn_authorization_context" in value:
        import capo_ec2.types.asn_authorization_context

        capo_ec2.types.asn_authorization_context._serialize_ec2_query(
            value["asn_authorization_context"],
            pairs,
            f"{key_prefix}AsnAuthorizationContext",
        )
