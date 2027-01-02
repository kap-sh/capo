"""Generated from Smithy shape ``com.amazonaws.codepipeline#RuleExecution``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.error_details
    import capo_codepipeline.types.execution_id
    import capo_codepipeline.types.execution_summary
    import capo_codepipeline.types.last_updated_by
    import capo_codepipeline.types.rule_execution_id
    import capo_codepipeline.types.rule_execution_status
    import capo_codepipeline.types.rule_execution_token
    import capo_codepipeline.types.timestamp
    import capo_codepipeline.types.url


class RuleExecution(TypedDict, closed=True):
    rule_execution_id: NotRequired[
        "capo_codepipeline.types.rule_execution_id.RuleExecutionId"
    ]
    """<p>The execution ID for the run of the rule.</p>"""
    status: NotRequired[
        "capo_codepipeline.types.rule_execution_status.RuleExecutionStatus"
    ]
    """<p>The status of the run of the rule, such as FAILED.</p>"""
    summary: NotRequired["capo_codepipeline.types.execution_summary.ExecutionSummary"]
    """<p>A summary of the run of the rule.</p>"""
    last_status_change: NotRequired["capo_codepipeline.types.timestamp.Timestamp"]
    """<p>The last status change of the rule.</p>"""
    token: NotRequired[
        "capo_codepipeline.types.rule_execution_token.RuleExecutionToken"
    ]
    """<p>The system-generated token used to identify a unique request.</p>"""
    last_updated_by: NotRequired[
        "capo_codepipeline.types.last_updated_by.LastUpdatedBy"
    ]
    """<p>The ARN of the user who last changed the rule.</p>"""
    external_execution_id: NotRequired[
        "capo_codepipeline.types.execution_id.ExecutionId"
    ]
    """<p>The external ID of the run of the rule.</p>"""
    external_execution_url: NotRequired["capo_codepipeline.types.url.Url"]
    """<p>The URL of a resource external to Amazon Web Services that is used when running the rule (for example, an external repository URL).</p>"""
    error_details: NotRequired["capo_codepipeline.types.error_details.ErrorDetails"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RuleExecution:
    out: RuleExecution = {}  # type: ignore[typeddict-item]
    if data.get("ruleExecutionId") is not None:
        out["rule_execution_id"] = data["ruleExecutionId"]
    if data.get("status") is not None:
        import capo_codepipeline.types.rule_execution_status

        out["status"] = (
            capo_codepipeline.types.rule_execution_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("summary") is not None:
        out["summary"] = data["summary"]
    if data.get("lastStatusChange") is not None:
        import capo_codepipeline.types.timestamp

        out["last_status_change"] = (
            capo_codepipeline.types.timestamp._deserialize_aws_json_1_1(
                data["lastStatusChange"]
            )
        )
    if data.get("token") is not None:
        out["token"] = data["token"]
    if data.get("lastUpdatedBy") is not None:
        out["last_updated_by"] = data["lastUpdatedBy"]
    if data.get("externalExecutionId") is not None:
        out["external_execution_id"] = data["externalExecutionId"]
    if data.get("externalExecutionUrl") is not None:
        out["external_execution_url"] = data["externalExecutionUrl"]
    if data.get("errorDetails") is not None:
        import capo_codepipeline.types.error_details

        out["error_details"] = (
            capo_codepipeline.types.error_details._deserialize_aws_json_1_1(
                data["errorDetails"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> RuleExecution:
    out: RuleExecution = {}  # type: ignore[typeddict-item]
    if data.get("ruleExecutionId") is not None:
        out["rule_execution_id"] = data["ruleExecutionId"]
    if data.get("status") is not None:
        import capo_codepipeline.types.rule_execution_status

        out["status"] = capo_codepipeline.types.rule_execution_status._deserialize_cbor(
            data["status"]
        )
    if data.get("summary") is not None:
        out["summary"] = data["summary"]
    if data.get("lastStatusChange") is not None:
        import capo_codepipeline.types.timestamp

        out["last_status_change"] = capo_codepipeline.types.timestamp._deserialize_cbor(
            data["lastStatusChange"]
        )
    if data.get("token") is not None:
        out["token"] = data["token"]
    if data.get("lastUpdatedBy") is not None:
        out["last_updated_by"] = data["lastUpdatedBy"]
    if data.get("externalExecutionId") is not None:
        out["external_execution_id"] = data["externalExecutionId"]
    if data.get("externalExecutionUrl") is not None:
        out["external_execution_url"] = data["externalExecutionUrl"]
    if data.get("errorDetails") is not None:
        import capo_codepipeline.types.error_details

        out["error_details"] = capo_codepipeline.types.error_details._deserialize_cbor(
            data["errorDetails"]
        )
    return out
