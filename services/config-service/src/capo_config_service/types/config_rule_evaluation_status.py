"""Generated from Smithy shape ``com.amazonaws.configservice#ConfigRuleEvaluationStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.boolean
    import capo_config_service.types.config_rule_name
    import capo_config_service.types.date
    import capo_config_service.types.string


class ConfigRuleEvaluationStatus(TypedDict, closed=True):
    config_rule_name: NotRequired[
        "capo_config_service.types.config_rule_name.ConfigRuleName"
    ]
    """<p>The name of the Config rule.</p>"""
    config_rule_arn: NotRequired["capo_config_service.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the Config rule.</p>"""
    config_rule_id: NotRequired["capo_config_service.types.string.String"]
    """<p>The ID of the Config rule.</p>"""
    last_successful_invocation_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time that Config last successfully invoked the Config rule to evaluate your Amazon Web Services resources.</p>"""
    last_failed_invocation_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time that Config last failed to invoke the Config rule to evaluate your Amazon Web Services resources.</p>"""
    last_successful_evaluation_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time that Config last successfully evaluated your Amazon Web Services resources against the rule.</p>"""
    last_failed_evaluation_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time that Config last failed to evaluate your Amazon Web Services resources against the rule.</p>"""
    first_activated_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time that you first activated the Config rule.</p>"""
    last_deactivated_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time that you last turned off the Config rule.</p>"""
    last_error_code: NotRequired["capo_config_service.types.string.String"]
    """<p>The error code that Config returned when the rule last failed.</p>"""
    last_error_message: NotRequired["capo_config_service.types.string.String"]
    """<p>The error message that Config returned when the rule last failed.</p>"""
    first_evaluation_started: "capo_config_service.types.boolean.Boolean"
    """<p>Indicates whether Config has evaluated your resources against the rule at least once.</p> <ul> <li> <p> <code>true</code> - Config has evaluated your Amazon Web Services resources against the rule at least once.</p> </li> <li> <p> <code>false</code> - Config has not finished evaluating your Amazon Web Services resources against the rule at least once.</p> </li> </ul>"""
    last_debug_log_delivery_status: NotRequired[
        "capo_config_service.types.string.String"
    ]
    """<p>The status of the last attempted delivery of a debug log for your Config Custom Policy rules. Either <code>Successful</code> or <code>Failed</code>.</p>"""
    last_debug_log_delivery_status_reason: NotRequired[
        "capo_config_service.types.string.String"
    ]
    """<p>The reason Config was not able to deliver a debug log. This is for the last failed attempt to retrieve a debug log for your Config Custom Policy rules.</p>"""
    last_debug_log_delivery_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time Config last attempted to deliver a debug log for your Config Custom Policy rules.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ConfigRuleEvaluationStatus:
    out: ConfigRuleEvaluationStatus = {}  # type: ignore[typeddict-item]
    if data.get("ConfigRuleName") is not None:
        out["config_rule_name"] = data["ConfigRuleName"]
    if data.get("ConfigRuleArn") is not None:
        out["config_rule_arn"] = data["ConfigRuleArn"]
    if data.get("ConfigRuleId") is not None:
        out["config_rule_id"] = data["ConfigRuleId"]
    if data.get("LastSuccessfulInvocationTime") is not None:
        import capo_config_service.types.date

        out["last_successful_invocation_time"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["LastSuccessfulInvocationTime"]
            )
        )
    if data.get("LastFailedInvocationTime") is not None:
        import capo_config_service.types.date

        out["last_failed_invocation_time"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["LastFailedInvocationTime"]
            )
        )
    if data.get("LastSuccessfulEvaluationTime") is not None:
        import capo_config_service.types.date

        out["last_successful_evaluation_time"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["LastSuccessfulEvaluationTime"]
            )
        )
    if data.get("LastFailedEvaluationTime") is not None:
        import capo_config_service.types.date

        out["last_failed_evaluation_time"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["LastFailedEvaluationTime"]
            )
        )
    if data.get("FirstActivatedTime") is not None:
        import capo_config_service.types.date

        out["first_activated_time"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["FirstActivatedTime"]
            )
        )
    if data.get("LastDeactivatedTime") is not None:
        import capo_config_service.types.date

        out["last_deactivated_time"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["LastDeactivatedTime"]
            )
        )
    if data.get("LastErrorCode") is not None:
        out["last_error_code"] = data["LastErrorCode"]
    if data.get("LastErrorMessage") is not None:
        out["last_error_message"] = data["LastErrorMessage"]
    if data.get("FirstEvaluationStarted") is not None:
        out["first_evaluation_started"] = data["FirstEvaluationStarted"]
    else:
        out["first_evaluation_started"] = False
    if data.get("LastDebugLogDeliveryStatus") is not None:
        out["last_debug_log_delivery_status"] = data["LastDebugLogDeliveryStatus"]
    if data.get("LastDebugLogDeliveryStatusReason") is not None:
        out["last_debug_log_delivery_status_reason"] = data[
            "LastDebugLogDeliveryStatusReason"
        ]
    if data.get("LastDebugLogDeliveryTime") is not None:
        import capo_config_service.types.date

        out["last_debug_log_delivery_time"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["LastDebugLogDeliveryTime"]
            )
        )
    return out
