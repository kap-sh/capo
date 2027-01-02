"""Generated from Smithy shape ``com.amazonaws.configservice#EvaluationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.compliance_type
    import capo_config_service.types.date
    import capo_config_service.types.evaluation_result_identifier
    import capo_config_service.types.string
    import capo_config_service.types.string_with_char_limit256


class EvaluationResult(TypedDict, closed=True):
    evaluation_result_identifier: NotRequired[
        "capo_config_service.types.evaluation_result_identifier.EvaluationResultIdentifier"
    ]
    """<p>Uniquely identifies the evaluation result.</p>"""
    compliance_type: NotRequired[
        "capo_config_service.types.compliance_type.ComplianceType"
    ]
    """<p>Indicates whether the Amazon Web Services resource complies with the Config rule that evaluated it.</p> <p>For the <code>EvaluationResult</code> data type, Config supports only the <code>COMPLIANT</code>, <code>NON_COMPLIANT</code>, and <code>NOT_APPLICABLE</code> values. Config does not support the <code>INSUFFICIENT_DATA</code> value for the <code>EvaluationResult</code> data type.</p>"""
    result_recorded_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time when Config recorded the evaluation result.</p>"""
    config_rule_invoked_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time when the Config rule evaluated the Amazon Web Services resource.</p>"""
    annotation: NotRequired[
        "capo_config_service.types.string_with_char_limit256.StringWithCharLimit256"
    ]
    """<p>Supplementary information about how the evaluation determined the compliance.</p>"""
    result_token: NotRequired["capo_config_service.types.string.String"]
    """<p>An encrypted token that associates an evaluation with an Config rule. The token identifies the rule, the Amazon Web Services resource being evaluated, and the event that triggered the evaluation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EvaluationResult:
    out: EvaluationResult = {}  # type: ignore[typeddict-item]
    if data.get("EvaluationResultIdentifier") is not None:
        import capo_config_service.types.evaluation_result_identifier

        out["evaluation_result_identifier"] = (
            capo_config_service.types.evaluation_result_identifier._deserialize_aws_json_1_1(
                data["EvaluationResultIdentifier"]
            )
        )
    if data.get("ComplianceType") is not None:
        import capo_config_service.types.compliance_type

        out["compliance_type"] = (
            capo_config_service.types.compliance_type._deserialize_aws_json_1_1(
                data["ComplianceType"]
            )
        )
    if data.get("ResultRecordedTime") is not None:
        import capo_config_service.types.date

        out["result_recorded_time"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["ResultRecordedTime"]
            )
        )
    if data.get("ConfigRuleInvokedTime") is not None:
        import capo_config_service.types.date

        out["config_rule_invoked_time"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["ConfigRuleInvokedTime"]
            )
        )
    if data.get("Annotation") is not None:
        out["annotation"] = data["Annotation"]
    if data.get("ResultToken") is not None:
        out["result_token"] = data["ResultToken"]
    return out
