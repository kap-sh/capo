"""Generated from Smithy shape ``com.amazonaws.ec2#AssociateEnclaveCertificateIamRoleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.certificate_id
    import capo_ec2.types.role_id


class AssociateEnclaveCertificateIamRoleRequest(TypedDict, closed=True):
    certificate_arn: NotRequired["capo_ec2.types.certificate_id.CertificateId"]
    """<p>The ARN of the ACM certificate with which to associate the IAM role.</p>"""
    role_arn: NotRequired["capo_ec2.types.role_id.RoleId"]
    """<p>The ARN of the IAM role to associate with the ACM certificate. You can associate up to 16 IAM roles with an ACM certificate.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AssociateEnclaveCertificateIamRoleRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "certificate_arn" in value:
        pairs.append((f"{key_prefix}CertificateArn", str(value["certificate_arn"])))
    if "role_arn" in value:
        pairs.append((f"{key_prefix}RoleArn", str(value["role_arn"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
