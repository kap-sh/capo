"""Generated from Smithy shape ``com.amazonaws.ec2#PurchaseScheduledInstancesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.purchase_request_set
    import capo_ec2.types.string


class PurchaseScheduledInstancesRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier that ensures the idempotency of the request. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring Idempotency</a>.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    purchase_requests: NotRequired[
        "capo_ec2.types.purchase_request_set.PurchaseRequestSet"
    ]
    """<p>The purchase requests.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: PurchaseScheduledInstancesRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "purchase_requests" in value:
        import capo_ec2.types.purchase_request_set

        capo_ec2.types.purchase_request_set._serialize_ec2_query(
            value["purchase_requests"], pairs, f"{key_prefix}PurchaseRequest"
        )
