"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyVerifiedAccessEndpointPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string
    import capo_ec2.types.verified_access_endpoint_id
    import capo_ec2.types.verified_access_sse_specification_request


class ModifyVerifiedAccessEndpointPolicyRequest(TypedDict, closed=True):
    verified_access_endpoint_id: NotRequired[
        "capo_ec2.types.verified_access_endpoint_id.VerifiedAccessEndpointId"
    ]
    """<p>The ID of the Verified Access endpoint.</p>"""
    policy_enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>The status of the Verified Access policy.</p>"""
    policy_document: NotRequired["capo_ec2.types.string.String"]
    """<p>The Verified Access policy document.</p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see <a href="https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html">Ensuring idempotency</a>.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    sse_specification: NotRequired[
        "capo_ec2.types.verified_access_sse_specification_request.VerifiedAccessSseSpecificationRequest"
    ]
    """<p>The options for server side encryption.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyVerifiedAccessEndpointPolicyRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "verified_access_endpoint_id" in value:
        pairs.append(
            (
                f"{key_prefix}VerifiedAccessEndpointId",
                str(value["verified_access_endpoint_id"]),
            )
        )
    if "policy_enabled" in value:
        pairs.append(
            (
                f"{key_prefix}PolicyEnabled",
                "true" if value["policy_enabled"] else "false",
            )
        )
    if "policy_document" in value:
        pairs.append((f"{key_prefix}PolicyDocument", str(value["policy_document"])))
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "sse_specification" in value:
        import capo_ec2.types.verified_access_sse_specification_request

        capo_ec2.types.verified_access_sse_specification_request._serialize_ec2_query(
            value["sse_specification"], pairs, f"{key_prefix}SseSpecification"
        )
