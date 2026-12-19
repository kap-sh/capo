"""Generated from Smithy shape ``com.amazonaws.coda#CreateDelegationRenewalInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.client_token
    import capo_coda.types.delegation_arn
    import capo_coda.types.timestamp


class CreateDelegationRenewalInput(TypedDict, closed=True):
    client_token: NotRequired["capo_coda.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    delegation_arn: "capo_coda.types.delegation_arn.DelegationArn"
    """<p>The ARN of the delegation to renew.</p>"""
    proposed_expires_at: "capo_coda.types.timestamp.Timestamp"
    """<p>The proposed expiration date and time. The value must be in the future, after the delegation's current <code>ExpiresAt</code>, and no later than 23:59:59 UTC (inclusive) on the date 3 calendar years after the UTC date of the request (February 28 for a request on February 29).</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CreateDelegationRenewalInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["DelegationArn"] = value["delegation_arn"]
    import capo_coda.types.timestamp

    out["ProposedExpiresAt"] = capo_coda.types.timestamp.serialize_aws_json_1_0(
        value["proposed_expires_at"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> CreateDelegationRenewalInput:
    out: CreateDelegationRenewalInput = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("DelegationArn") is not None:
        out["delegation_arn"] = data["DelegationArn"]
    else:
        out["delegation_arn"] = ""
    if data.get("ProposedExpiresAt") is not None:
        import capo_coda.types.timestamp

        out["proposed_expires_at"] = capo_coda.types.timestamp.deserialize_aws_json_1_0(
            data["ProposedExpiresAt"]
        )
    else:
        import datetime

        out["proposed_expires_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
