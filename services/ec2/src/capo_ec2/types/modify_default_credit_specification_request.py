"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyDefaultCreditSpecificationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string
    import capo_ec2.types.unlimited_supported_instance_family


class ModifyDefaultCreditSpecificationRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    instance_family: NotRequired[
        "capo_ec2.types.unlimited_supported_instance_family.UnlimitedSupportedInstanceFamily"
    ]
    """<p>The instance family.</p>"""
    cpu_credits: NotRequired["capo_ec2.types.string.String"]
    """<p>The credit option for CPU usage of the instance family.</p> <p>Valid Values: <code>standard</code> | <code>unlimited</code> </p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyDefaultCreditSpecificationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "instance_family" in value:
        import capo_ec2.types.unlimited_supported_instance_family

        capo_ec2.types.unlimited_supported_instance_family._serialize_ec2_query(
            value["instance_family"], pairs, f"{key_prefix}InstanceFamily"
        )
    if "cpu_credits" in value:
        pairs.append((f"{key_prefix}CpuCredits", str(value["cpu_credits"])))
