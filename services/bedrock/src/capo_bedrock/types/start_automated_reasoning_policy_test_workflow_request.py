"""Generated from Smithy shape ``com.amazonaws.bedrock#StartAutomatedReasoningPolicyTestWorkflowRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_arn
    import capo_bedrock.types.automated_reasoning_policy_build_workflow_id
    import capo_bedrock.types.automated_reasoning_policy_test_case_id_list
    import capo_bedrock.types.idempotency_token


class StartAutomatedReasoningPolicyTestWorkflowRequest(TypedDict, closed=True):
    policy_arn: (
        "capo_bedrock.types.automated_reasoning_policy_arn.AutomatedReasoningPolicyArn"
    )
    """<p>The Amazon Resource Name (ARN) of the Automated Reasoning policy to test.</p>"""
    build_workflow_id: "capo_bedrock.types.automated_reasoning_policy_build_workflow_id.AutomatedReasoningPolicyBuildWorkflowId"
    """<p>The build workflow identifier. The build workflow must show a <code>COMPLETED</code> status before running tests.</p>"""
    test_case_ids: NotRequired[
        "capo_bedrock.types.automated_reasoning_policy_test_case_id_list.AutomatedReasoningPolicyTestCaseIdList"
    ]
    """<p>The list of test identifiers to run. If not provided, all tests for the policy are run.</p>"""
    client_request_token: NotRequired[
        "capo_bedrock.types.idempotency_token.IdempotencyToken"
    ]
    """<p>A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request but doesn't return an error.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartAutomatedReasoningPolicyTestWorkflowRequest) -> dict:
    out: dict = {}
    if "test_case_ids" in value:
        import capo_bedrock.types.automated_reasoning_policy_test_case_id_list

        out["testCaseIds"] = (
            capo_bedrock.types.automated_reasoning_policy_test_case_id_list.serialize_json(
                value["test_case_ids"]
            )
        )
    if "client_request_token" in value:
        out["clientRequestToken"] = value["client_request_token"]
    return out


def deserialize_json(data: dict) -> StartAutomatedReasoningPolicyTestWorkflowRequest:
    out: StartAutomatedReasoningPolicyTestWorkflowRequest = {}  # type: ignore[typeddict-item]
    if data.get("policyArn") is not None:
        out["policy_arn"] = data["policyArn"]
    else:
        out["policy_arn"] = ""
    if data.get("buildWorkflowId") is not None:
        out["build_workflow_id"] = data["buildWorkflowId"]
    else:
        out["build_workflow_id"] = ""
    if data.get("testCaseIds") is not None:
        import capo_bedrock.types.automated_reasoning_policy_test_case_id_list

        out["test_case_ids"] = (
            capo_bedrock.types.automated_reasoning_policy_test_case_id_list.deserialize_json(
                data["testCaseIds"]
            )
        )
    if data.get("clientRequestToken") is not None:
        out["client_request_token"] = data["clientRequestToken"]
    return out
