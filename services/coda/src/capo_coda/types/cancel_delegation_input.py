"""Generated from Smithy shape ``com.amazonaws.coda#CancelDelegationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.client_token
    import capo_coda.types.delegation_arn


class CancelDelegationInput(TypedDict, closed=True):
    client_token: NotRequired["capo_coda.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    delegation_arn: "capo_coda.types.delegation_arn.DelegationArn"
    """<p>The ARN of the delegation to cancel.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CancelDelegationInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["DelegationArn"] = value["delegation_arn"]
    return out
