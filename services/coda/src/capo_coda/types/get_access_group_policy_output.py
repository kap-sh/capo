"""Generated from Smithy shape ``com.amazonaws.coda#GetAccessGroupPolicyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_coda.types.policy_document


class GetAccessGroupPolicyOutput(TypedDict, closed=True):
    policy_document: "capo_coda.types.policy_document.PolicyDocument"
    """<p>The resource policy of the access group.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetAccessGroupPolicyOutput) -> dict:
    out: dict = {}
    out["PolicyDocument"] = value["policy_document"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetAccessGroupPolicyOutput:
    out: GetAccessGroupPolicyOutput = {}  # type: ignore[typeddict-item]
    if data.get("PolicyDocument") is not None:
        out["policy_document"] = data["PolicyDocument"]
    else:
        out["policy_document"] = ""
    return out
