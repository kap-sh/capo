"""Generated from Smithy shape ``com.amazonaws.coda#RejectDelegationRenewalInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.client_token
    import capo_coda.types.delegation_arn


class RejectDelegationRenewalInput(TypedDict, closed=True):
    client_token: NotRequired["capo_coda.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    delegation_arn: "capo_coda.types.delegation_arn.DelegationArn"
    """<p>The ARN of the delegation whose pending renewal to reject.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: RejectDelegationRenewalInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["DelegationArn"] = value["delegation_arn"]
    return out


def deserialize_aws_json_1_0(data: dict) -> RejectDelegationRenewalInput:
    out: RejectDelegationRenewalInput = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("DelegationArn") is not None:
        out["delegation_arn"] = data["DelegationArn"]
    else:
        out["delegation_arn"] = ""
    return out
