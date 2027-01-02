"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteIpamExternalResourceVerificationTokenRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.ipam_external_resource_verification_token_id


class DeleteIpamExternalResourceVerificationTokenRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>A check for whether you have the required permissions for the action without actually making the request and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    ipam_external_resource_verification_token_id: NotRequired[
        "capo_ec2.types.ipam_external_resource_verification_token_id.IpamExternalResourceVerificationTokenId"
    ]
    """<p>The token ID.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DeleteIpamExternalResourceVerificationTokenRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "ipam_external_resource_verification_token_id" in value:
        pairs.append(
            (
                f"{key_prefix}IpamExternalResourceVerificationTokenId",
                str(value["ipam_external_resource_verification_token_id"]),
            )
        )
