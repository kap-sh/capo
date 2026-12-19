"""Generated from Smithy shape ``com.amazonaws.coda#GetAccessGroupPolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_coda.types.access_group_arn


class GetAccessGroupPolicyInput(TypedDict, closed=True):
    access_group_arn: "capo_coda.types.access_group_arn.AccessGroupArn"
    """<p>The ARN of the access group whose resource policy to return.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetAccessGroupPolicyInput) -> dict:
    out: dict = {}
    out["AccessGroupArn"] = value["access_group_arn"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetAccessGroupPolicyInput:
    out: GetAccessGroupPolicyInput = {}  # type: ignore[typeddict-item]
    if data.get("AccessGroupArn") is not None:
        out["access_group_arn"] = data["AccessGroupArn"]
    else:
        out["access_group_arn"] = ""
    return out
