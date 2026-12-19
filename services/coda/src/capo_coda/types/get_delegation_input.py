"""Generated from Smithy shape ``com.amazonaws.coda#GetDelegationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_coda.types.delegation_arn


class GetDelegationInput(TypedDict, closed=True):
    delegation_arn: "capo_coda.types.delegation_arn.DelegationArn"
    """<p>The ARN of the delegation to return.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetDelegationInput) -> dict:
    out: dict = {}
    out["DelegationArn"] = value["delegation_arn"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetDelegationInput:
    out: GetDelegationInput = {}  # type: ignore[typeddict-item]
    if data.get("DelegationArn") is not None:
        out["delegation_arn"] = data["DelegationArn"]
    else:
        out["delegation_arn"] = ""
    return out
