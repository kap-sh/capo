"""Generated from Smithy shape ``com.amazonaws.iamtoolbox#GetRequestAuthorizationPolicyOutput``."""

from typing_extensions import TypedDict


class GetRequestAuthorizationPolicyOutput(TypedDict, closed=True):
    policy_document: "object"
    """<p>The policy document evaluated for the denied request, returned as a JSON object.</p> <p>For some AWS services and policy types, this document might be an optimized version of the policy. Statements that apply to services that aren't involved in the authorization might be missing, and the <code>Action</code> element of the remaining statements might list only the actions required by the service to authorize your request. If no statement is necessary to evaluate the request, IAM might replace the entire content of the policy with a single statement that has the <code>Sid</code> value <code>DummyImplicitDeny</code>. This statement allows nothing, and doesn't mean that your policy is empty. The optimization doesn't change the result of the evaluation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRequestAuthorizationPolicyOutput) -> dict:
    out: dict = {}
    out["policyDocument"] = value["policy_document"]
    return out


def deserialize_json(data: dict) -> GetRequestAuthorizationPolicyOutput:
    out: GetRequestAuthorizationPolicyOutput = {}  # type: ignore[typeddict-item]
    if data.get("policyDocument") is not None:
        out["policy_document"] = data["policyDocument"]
    else:
        out["policy_document"] = None
    return out
