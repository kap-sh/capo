"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyInstanceCreditSpecificationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.instance_credit_specification_list_request
    import capo_ec2.types.string


class ModifyInstanceCreditSpecificationRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring Idempotency</a>.</p>"""
    instance_credit_specifications: NotRequired[
        "capo_ec2.types.instance_credit_specification_list_request.InstanceCreditSpecificationListRequest"
    ]
    """<p>Information about the credit option for CPU usage.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyInstanceCreditSpecificationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "instance_credit_specifications" in value:
        import capo_ec2.types.instance_credit_specification_list_request

        capo_ec2.types.instance_credit_specification_list_request._serialize_ec2_query(
            value["instance_credit_specifications"],
            pairs,
            f"{key_prefix}InstanceCreditSpecification",
        )
