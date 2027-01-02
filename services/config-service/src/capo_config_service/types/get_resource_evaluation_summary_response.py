"""Generated from Smithy shape ``com.amazonaws.configservice#GetResourceEvaluationSummaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.compliance_type
    import capo_config_service.types.date
    import capo_config_service.types.evaluation_context
    import capo_config_service.types.evaluation_mode
    import capo_config_service.types.evaluation_status
    import capo_config_service.types.resource_details
    import capo_config_service.types.resource_evaluation_id


class GetResourceEvaluationSummaryResponse(TypedDict, closed=True):
    resource_evaluation_id: NotRequired[
        "capo_config_service.types.resource_evaluation_id.ResourceEvaluationId"
    ]
    """<p>The unique <code>ResourceEvaluationId</code> of Amazon Web Services resource execution for which you want to retrieve the evaluation summary.</p>"""
    evaluation_mode: NotRequired[
        "capo_config_service.types.evaluation_mode.EvaluationMode"
    ]
    """<p>Lists results of the mode that you requested to retrieve the resource evaluation summary. The valid values are Detective or Proactive.</p>"""
    evaluation_status: NotRequired[
        "capo_config_service.types.evaluation_status.EvaluationStatus"
    ]
    """<p>Returns an <code>EvaluationStatus</code> object.</p>"""
    evaluation_start_timestamp: NotRequired["capo_config_service.types.date.Date"]
    """<p>The start timestamp when Config rule starts evaluating compliance for the provided resource details.</p>"""
    compliance: NotRequired["capo_config_service.types.compliance_type.ComplianceType"]
    """<p>The compliance status of the resource evaluation summary.</p>"""
    evaluation_context: NotRequired[
        "capo_config_service.types.evaluation_context.EvaluationContext"
    ]
    """<p>Returns an <code>EvaluationContext</code> object.</p>"""
    resource_details: NotRequired[
        "capo_config_service.types.resource_details.ResourceDetails"
    ]
    """<p>Returns a <code>ResourceDetails</code> object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetResourceEvaluationSummaryResponse:
    out: GetResourceEvaluationSummaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceEvaluationId") is not None:
        out["resource_evaluation_id"] = data["ResourceEvaluationId"]
    if data.get("EvaluationMode") is not None:
        import capo_config_service.types.evaluation_mode

        out["evaluation_mode"] = (
            capo_config_service.types.evaluation_mode._deserialize_aws_json_1_1(
                data["EvaluationMode"]
            )
        )
    if data.get("EvaluationStatus") is not None:
        import capo_config_service.types.evaluation_status

        out["evaluation_status"] = (
            capo_config_service.types.evaluation_status._deserialize_aws_json_1_1(
                data["EvaluationStatus"]
            )
        )
    if data.get("EvaluationStartTimestamp") is not None:
        import capo_config_service.types.date

        out["evaluation_start_timestamp"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["EvaluationStartTimestamp"]
            )
        )
    if data.get("Compliance") is not None:
        import capo_config_service.types.compliance_type

        out["compliance"] = (
            capo_config_service.types.compliance_type._deserialize_aws_json_1_1(
                data["Compliance"]
            )
        )
    if data.get("EvaluationContext") is not None:
        import capo_config_service.types.evaluation_context

        out["evaluation_context"] = (
            capo_config_service.types.evaluation_context._deserialize_aws_json_1_1(
                data["EvaluationContext"]
            )
        )
    if data.get("ResourceDetails") is not None:
        import capo_config_service.types.resource_details

        out["resource_details"] = (
            capo_config_service.types.resource_details._deserialize_aws_json_1_1(
                data["ResourceDetails"]
            )
        )
    return out
