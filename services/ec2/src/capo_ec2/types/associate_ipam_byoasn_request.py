"""Generated from Smithy shape ``com.amazonaws.ec2#AssociateIpamByoasnRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string


class AssociateIpamByoasnRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    asn: NotRequired["capo_ec2.types.string.String"]
    """<p>A public 2-byte or 4-byte ASN.</p>"""
    cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>The BYOIP CIDR you want to associate with an ASN.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AssociateIpamByoasnRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "asn" in value:
        pairs.append((f"{key_prefix}Asn", str(value["asn"])))
    if "cidr" in value:
        pairs.append((f"{key_prefix}Cidr", str(value["cidr"])))
