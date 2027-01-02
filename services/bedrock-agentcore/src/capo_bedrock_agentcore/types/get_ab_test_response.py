"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#GetABTestResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_bedrock_agentcore.types.ab_test_arn
    import capo_bedrock_agentcore.types.ab_test_description
    import capo_bedrock_agentcore.types.ab_test_evaluation_config
    import capo_bedrock_agentcore.types.ab_test_execution_status
    import capo_bedrock_agentcore.types.ab_test_id
    import capo_bedrock_agentcore.types.ab_test_name
    import capo_bedrock_agentcore.types.ab_test_results
    import capo_bedrock_agentcore.types.ab_test_status
    import capo_bedrock_agentcore.types.error_details_list
    import capo_bedrock_agentcore.types.gateway_arn
    import capo_bedrock_agentcore.types.gateway_filter
    import capo_bedrock_agentcore.types.role_arn
    import capo_bedrock_agentcore.types.variant_list


class GetABTestResponse(TypedDict, closed=True):
    ab_test_id: "capo_bedrock_agentcore.types.ab_test_id.ABTestId"
    """<p>The unique identifier of the A/B test.</p>"""
    ab_test_arn: "capo_bedrock_agentcore.types.ab_test_arn.ABTestArn"
    """<p>The Amazon Resource Name (ARN) of the A/B test.</p>"""
    name: "capo_bedrock_agentcore.types.ab_test_name.ABTestName"
    """<p>The name of the A/B test.</p>"""
    description: NotRequired[
        "capo_bedrock_agentcore.types.ab_test_description.ABTestDescription"
    ]
    """<p>The description of the A/B test.</p>"""
    status: "capo_bedrock_agentcore.types.ab_test_status.ABTestStatus"
    """<p>The current status of the A/B test.</p>"""
    execution_status: (
        "capo_bedrock_agentcore.types.ab_test_execution_status.ABTestExecutionStatus"
    )
    """<p>The execution status indicating whether the A/B test is currently running.</p>"""
    gateway_arn: "capo_bedrock_agentcore.types.gateway_arn.GatewayArn"
    """<p>The Amazon Resource Name (ARN) of the gateway used for traffic splitting.</p>"""
    variants: "capo_bedrock_agentcore.types.variant_list.VariantList"
    """<p>The list of variants in the A/B test.</p>"""
    gateway_filter: NotRequired[
        "capo_bedrock_agentcore.types.gateway_filter.GatewayFilter"
    ]
    """<p>The gateway filter restricting which target paths are included.</p>"""
    evaluation_config: (
        "capo_bedrock_agentcore.types.ab_test_evaluation_config.ABTestEvaluationConfig"
    )
    """<p>The evaluation configuration for measuring variant performance.</p>"""
    role_arn: NotRequired["capo_bedrock_agentcore.types.role_arn.RoleArn"]
    """<p>The IAM role ARN used by the A/B test.</p>"""
    current_run_id: NotRequired["str"]
    """<p>The identifier of the current run of the A/B test.</p>"""
    error_details: NotRequired[
        "capo_bedrock_agentcore.types.error_details_list.ErrorDetailsList"
    ]
    """<p>The error details if the A/B test encountered failures.</p>"""
    started_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the A/B test was started.</p>"""
    stopped_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the A/B test was stopped.</p>"""
    max_duration_expires_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the A/B test will automatically expire.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the A/B test was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The timestamp when the A/B test was last updated.</p>"""
    results: NotRequired["capo_bedrock_agentcore.types.ab_test_results.ABTestResults"]
    """<p>The statistical results of the A/B test, including per-evaluator metrics and significance analysis.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetABTestResponse:
    out: GetABTestResponse = {}  # type: ignore[typeddict-item]
    if data.get("abTestId") is not None:
        out["ab_test_id"] = data["abTestId"]
    else:
        out["ab_test_id"] = ""
    if data.get("abTestArn") is not None:
        out["ab_test_arn"] = data["abTestArn"]
    else:
        out["ab_test_arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("status") is not None:
        import capo_bedrock_agentcore.types.ab_test_status

        out["status"] = capo_bedrock_agentcore.types.ab_test_status._deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_bedrock_agentcore.types.ab_test_status.ABTestStatus", ""
        )
    if data.get("executionStatus") is not None:
        import capo_bedrock_agentcore.types.ab_test_execution_status

        out["execution_status"] = (
            capo_bedrock_agentcore.types.ab_test_execution_status._deserialize_json(
                data["executionStatus"]
            )
        )
    else:
        import typing

        out["execution_status"] = typing.cast(
            "capo_bedrock_agentcore.types.ab_test_execution_status.ABTestExecutionStatus",
            "",
        )
    if data.get("gatewayArn") is not None:
        out["gateway_arn"] = data["gatewayArn"]
    else:
        out["gateway_arn"] = ""
    if data.get("variants") is not None:
        import capo_bedrock_agentcore.types.variant_list

        out["variants"] = capo_bedrock_agentcore.types.variant_list._deserialize_json(
            data["variants"]
        )
    else:
        out["variants"] = []
    if data.get("gatewayFilter") is not None:
        import capo_bedrock_agentcore.types.gateway_filter

        out["gateway_filter"] = (
            capo_bedrock_agentcore.types.gateway_filter._deserialize_json(
                data["gatewayFilter"]
            )
        )
    if data.get("evaluationConfig") is not None:
        import capo_bedrock_agentcore.types.ab_test_evaluation_config

        out["evaluation_config"] = (
            capo_bedrock_agentcore.types.ab_test_evaluation_config._deserialize_json(
                data["evaluationConfig"]
            )
        )
    else:
        out["evaluation_config"] = {"$unknown": {"name": ""}}
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("currentRunId") is not None:
        out["current_run_id"] = data["currentRunId"]
    if data.get("errorDetails") is not None:
        import capo_bedrock_agentcore.types.error_details_list

        out["error_details"] = (
            capo_bedrock_agentcore.types.error_details_list._deserialize_json(
                data["errorDetails"]
            )
        )
    if data.get("startedAt") is not None:
        import capo_bedrock_agentcore.types._prelude.timestamp

        out["started_at"] = (
            capo_bedrock_agentcore.types._prelude.timestamp._deserialize_json(
                data["startedAt"]
            )
        )
    if data.get("stoppedAt") is not None:
        import capo_bedrock_agentcore.types._prelude.timestamp

        out["stopped_at"] = (
            capo_bedrock_agentcore.types._prelude.timestamp._deserialize_json(
                data["stoppedAt"]
            )
        )
    if data.get("maxDurationExpiresAt") is not None:
        import capo_bedrock_agentcore.types._prelude.timestamp

        out["max_duration_expires_at"] = (
            capo_bedrock_agentcore.types._prelude.timestamp._deserialize_json(
                data["maxDurationExpiresAt"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_bedrock_agentcore.types._prelude.timestamp

        out["created_at"] = (
            capo_bedrock_agentcore.types._prelude.timestamp._deserialize_json(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_bedrock_agentcore.types._prelude.timestamp

        out["updated_at"] = (
            capo_bedrock_agentcore.types._prelude.timestamp._deserialize_json(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("results") is not None:
        import capo_bedrock_agentcore.types.ab_test_results

        out["results"] = capo_bedrock_agentcore.types.ab_test_results._deserialize_json(
            data["results"]
        )
    return out
