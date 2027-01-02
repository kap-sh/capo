"""Generated from Smithy shape ``com.amazonaws.cloudwatch#LogAlarm``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.action_configuration
    import capo_cloudwatch.types.action_log_line_count
    import capo_cloudwatch.types.action_log_line_role_arn
    import capo_cloudwatch.types.actions_enabled
    import capo_cloudwatch.types.alarm_arn
    import capo_cloudwatch.types.alarm_description
    import capo_cloudwatch.types.alarm_name
    import capo_cloudwatch.types.comparison_operator
    import capo_cloudwatch.types.evaluation_state
    import capo_cloudwatch.types.query_results_to_alarm
    import capo_cloudwatch.types.query_results_to_evaluate
    import capo_cloudwatch.types.resource_list
    import capo_cloudwatch.types.scheduled_query_configuration
    import capo_cloudwatch.types.state_reason
    import capo_cloudwatch.types.state_reason_data
    import capo_cloudwatch.types.state_value
    import capo_cloudwatch.types.threshold
    import capo_cloudwatch.types.timestamp
    import capo_cloudwatch.types.treat_missing_data
    import capo_cloudwatch.types.warm_up_configuration


class LogAlarm(TypedDict, closed=True):
    alarm_name: NotRequired["capo_cloudwatch.types.alarm_name.AlarmName"]
    """<p>The name of the alarm.</p>"""
    alarm_arn: NotRequired["capo_cloudwatch.types.alarm_arn.AlarmArn"]
    """<p>The Amazon Resource Name (ARN) of the alarm.</p>"""
    alarm_description: NotRequired[
        "capo_cloudwatch.types.alarm_description.AlarmDescription"
    ]
    """<p>The description of the alarm.</p>"""
    alarm_configuration_updated_timestamp: NotRequired[
        "capo_cloudwatch.types.timestamp.Timestamp"
    ]
    """<p>The time stamp of the last update to the alarm configuration.</p>"""
    actions_enabled: NotRequired["capo_cloudwatch.types.actions_enabled.ActionsEnabled"]
    """<p>Indicates whether actions should be executed during any changes to the alarm state.</p>"""
    ok_actions: NotRequired["capo_cloudwatch.types.resource_list.ResourceList"]
    """<p>The actions to execute when this alarm transitions to the <code>OK</code> state from any other state. Each action is specified as an Amazon Resource Name (ARN).</p>"""
    alarm_actions: NotRequired["capo_cloudwatch.types.resource_list.ResourceList"]
    """<p>The actions to execute when this alarm transitions to the <code>ALARM</code> state from any other state. Each action is specified as an Amazon Resource Name (ARN).</p>"""
    insufficient_data_actions: NotRequired[
        "capo_cloudwatch.types.resource_list.ResourceList"
    ]
    """<p>The actions to execute when this alarm transitions to the <code>INSUFFICIENT_DATA</code> state from any other state. Each action is specified as an Amazon Resource Name (ARN).</p>"""
    state_value: NotRequired["capo_cloudwatch.types.state_value.StateValue"]
    """<p>The state value for the alarm.</p>"""
    state_reason: NotRequired["capo_cloudwatch.types.state_reason.StateReason"]
    """<p>An explanation for the alarm state, in text format.</p>"""
    state_reason_data: NotRequired[
        "capo_cloudwatch.types.state_reason_data.StateReasonData"
    ]
    """<p>An explanation for the alarm state, in JSON format.</p>"""
    state_updated_timestamp: NotRequired["capo_cloudwatch.types.timestamp.Timestamp"]
    """<p>The time stamp of the last update to the value of either the <code>StateValue</code> or <code>EvaluationState</code> parameters.</p>"""
    scheduled_query_configuration: NotRequired[
        "capo_cloudwatch.types.scheduled_query_configuration.ScheduledQueryConfiguration"
    ]
    """<p>The configuration of the underlying CloudWatch Logs scheduled query, including the query string, log groups, schedule, aggregation expression, and the ARN of the managed scheduled query.</p>"""
    query_results_to_evaluate: NotRequired[
        "capo_cloudwatch.types.query_results_to_evaluate.QueryResultsToEvaluate"
    ]
    """<p>The number of most recent scheduled query results that the alarm evaluates against the threshold (the N in M-of-N evaluation).</p>"""
    query_results_to_alarm: NotRequired[
        "capo_cloudwatch.types.query_results_to_alarm.QueryResultsToAlarm"
    ]
    """<p>The number of query results, out of the most recent <code>QueryResultsToEvaluate</code> results, that must breach the threshold to trigger the alarm to transition to <code>ALARM</code> (the M in M-of-N evaluation).</p>"""
    threshold: NotRequired["capo_cloudwatch.types.threshold.Threshold"]
    """<p>The value to compare with the aggregated query result.</p>"""
    comparison_operator: NotRequired[
        "capo_cloudwatch.types.comparison_operator.ComparisonOperator"
    ]
    """<p>The arithmetic operation to use when comparing the aggregated query result and the threshold. The aggregated query result is used as the first operand.</p>"""
    treat_missing_data: NotRequired[
        "capo_cloudwatch.types.treat_missing_data.TreatMissingData"
    ]
    """<p>How this alarm handles missing data points. Valid values are <code>breaching</code>, <code>notBreaching</code>, <code>ignore</code>, and <code>missing</code>.</p>"""
    state_transitioned_timestamp: NotRequired[
        "capo_cloudwatch.types.timestamp.Timestamp"
    ]
    """<p>The date and time that the alarm's <code>StateValue</code> most recently changed.</p>"""
    evaluation_state: NotRequired[
        "capo_cloudwatch.types.evaluation_state.EvaluationState"
    ]
    """<p>If the value of this field is <code>EVALUATION_ERROR</code>, it indicates configuration errors in the alarm setup that require review and correction. Refer to the <code>StateReason</code> field of the alarm for more details.</p> <p>If the value of this field is <code>EVALUATION_FAILURE</code>, it indicates temporary CloudWatch issues. We recommend manual monitoring until the issue is resolved.</p> <p>If the value of this field is <code>PARTIAL_DATA</code>, it indicates that the query returned the maximum 500 contributor groups but more matched. The alarm evaluates the available contributors, but results might be incomplete.</p>"""
    action_log_line_count: NotRequired[
        "capo_cloudwatch.types.action_log_line_count.ActionLogLineCount"
    ]
    """<p>The number of log lines from the most recent scheduled query execution that are included in alarm action notifications. Valid range is 0 through 50. A value of 0 means no log lines are included.</p>"""
    action_log_line_role_arn: NotRequired[
        "capo_cloudwatch.types.action_log_line_role_arn.ActionLogLineRoleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the IAM role that CloudWatch assumes to retrieve log events for inclusion in alarm action notifications. Set when <code>ActionLogLineCount</code> is greater than 0.</p>"""
    warm_up_configuration: NotRequired[
        "capo_cloudwatch.types.warm_up_configuration.WarmUpConfiguration"
    ]
    """<p>The warm-up configuration for the alarm. A warm-up period delays alarm evaluation after you create or update the alarm. During the warm-up period, the alarm stays in <code>INSUFFICIENT_DATA</code> and does not perform alarm actions.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-warm-up.html">Alarm warm-up periods</a> in the <i>Amazon CloudWatch User Guide</i>.</p>"""
    action_configuration: NotRequired[
        "capo_cloudwatch.types.action_configuration.ActionConfiguration"
    ]
    """<p>Settings that change the content of the notifications and events that the alarm sends when its state changes. These settings apply to the alarm's actions, whichever state triggers them.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> LogAlarm:
    out: LogAlarm = {}  # type: ignore[typeddict-item]
    if data.get("AlarmName") is not None:
        out["alarm_name"] = data["AlarmName"]
    if data.get("AlarmArn") is not None:
        out["alarm_arn"] = data["AlarmArn"]
    if data.get("AlarmDescription") is not None:
        out["alarm_description"] = data["AlarmDescription"]
    if data.get("AlarmConfigurationUpdatedTimestamp") is not None:
        import capo_cloudwatch.types.timestamp

        out["alarm_configuration_updated_timestamp"] = (
            capo_cloudwatch.types.timestamp._deserialize_aws_json_1_0(
                data["AlarmConfigurationUpdatedTimestamp"]
            )
        )
    if data.get("ActionsEnabled") is not None:
        out["actions_enabled"] = data["ActionsEnabled"]
    if data.get("OKActions") is not None:
        import capo_cloudwatch.types.resource_list

        out["ok_actions"] = (
            capo_cloudwatch.types.resource_list._deserialize_aws_json_1_0(
                data["OKActions"]
            )
        )
    if data.get("AlarmActions") is not None:
        import capo_cloudwatch.types.resource_list

        out["alarm_actions"] = (
            capo_cloudwatch.types.resource_list._deserialize_aws_json_1_0(
                data["AlarmActions"]
            )
        )
    if data.get("InsufficientDataActions") is not None:
        import capo_cloudwatch.types.resource_list

        out["insufficient_data_actions"] = (
            capo_cloudwatch.types.resource_list._deserialize_aws_json_1_0(
                data["InsufficientDataActions"]
            )
        )
    if data.get("StateValue") is not None:
        import capo_cloudwatch.types.state_value

        out["state_value"] = (
            capo_cloudwatch.types.state_value._deserialize_aws_json_1_0(
                data["StateValue"]
            )
        )
    if data.get("StateReason") is not None:
        out["state_reason"] = data["StateReason"]
    if data.get("StateReasonData") is not None:
        out["state_reason_data"] = data["StateReasonData"]
    if data.get("StateUpdatedTimestamp") is not None:
        import capo_cloudwatch.types.timestamp

        out["state_updated_timestamp"] = (
            capo_cloudwatch.types.timestamp._deserialize_aws_json_1_0(
                data["StateUpdatedTimestamp"]
            )
        )
    if data.get("ScheduledQueryConfiguration") is not None:
        import capo_cloudwatch.types.scheduled_query_configuration

        out["scheduled_query_configuration"] = (
            capo_cloudwatch.types.scheduled_query_configuration._deserialize_aws_json_1_0(
                data["ScheduledQueryConfiguration"]
            )
        )
    if data.get("QueryResultsToEvaluate") is not None:
        out["query_results_to_evaluate"] = data["QueryResultsToEvaluate"]
    if data.get("QueryResultsToAlarm") is not None:
        out["query_results_to_alarm"] = data["QueryResultsToAlarm"]
    if data.get("Threshold") is not None:
        out["threshold"] = float(data["Threshold"])
    if data.get("ComparisonOperator") is not None:
        import capo_cloudwatch.types.comparison_operator

        out["comparison_operator"] = (
            capo_cloudwatch.types.comparison_operator._deserialize_aws_json_1_0(
                data["ComparisonOperator"]
            )
        )
    if data.get("TreatMissingData") is not None:
        out["treat_missing_data"] = data["TreatMissingData"]
    if data.get("StateTransitionedTimestamp") is not None:
        import capo_cloudwatch.types.timestamp

        out["state_transitioned_timestamp"] = (
            capo_cloudwatch.types.timestamp._deserialize_aws_json_1_0(
                data["StateTransitionedTimestamp"]
            )
        )
    if data.get("EvaluationState") is not None:
        import capo_cloudwatch.types.evaluation_state

        out["evaluation_state"] = (
            capo_cloudwatch.types.evaluation_state._deserialize_aws_json_1_0(
                data["EvaluationState"]
            )
        )
    if data.get("ActionLogLineCount") is not None:
        out["action_log_line_count"] = data["ActionLogLineCount"]
    if data.get("ActionLogLineRoleArn") is not None:
        out["action_log_line_role_arn"] = data["ActionLogLineRoleArn"]
    if data.get("WarmUpConfiguration") is not None:
        import capo_cloudwatch.types.warm_up_configuration

        out["warm_up_configuration"] = (
            capo_cloudwatch.types.warm_up_configuration._deserialize_aws_json_1_0(
                data["WarmUpConfiguration"]
            )
        )
    if data.get("ActionConfiguration") is not None:
        import capo_cloudwatch.types.action_configuration

        out["action_configuration"] = (
            capo_cloudwatch.types.action_configuration._deserialize_aws_json_1_0(
                data["ActionConfiguration"]
            )
        )
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> LogAlarm:
    out: LogAlarm = {}  # type: ignore[typeddict-item]
    child_alarm_name = el.find("AlarmName")
    if child_alarm_name is not None:
        out["alarm_name"] = str(child_alarm_name.text or "")
    child_alarm_arn = el.find("AlarmArn")
    if child_alarm_arn is not None:
        out["alarm_arn"] = str(child_alarm_arn.text or "")
    child_alarm_description = el.find("AlarmDescription")
    if child_alarm_description is not None:
        out["alarm_description"] = str(child_alarm_description.text or "")
    child_alarm_configuration_updated_timestamp = el.find(
        "AlarmConfigurationUpdatedTimestamp"
    )
    if child_alarm_configuration_updated_timestamp is not None:
        import capo_cloudwatch.types.timestamp

        out["alarm_configuration_updated_timestamp"] = (
            capo_cloudwatch.types.timestamp._deserialize_query(
                child_alarm_configuration_updated_timestamp
            )
        )
    child_actions_enabled = el.find("ActionsEnabled")
    if child_actions_enabled is not None:
        out["actions_enabled"] = (child_actions_enabled.text or "").lower() == "true"
    child_ok_actions = el.find("OKActions")
    if child_ok_actions is not None:
        import capo_cloudwatch.types.resource_list

        out["ok_actions"] = capo_cloudwatch.types.resource_list._deserialize_query(
            child_ok_actions
        )
    child_alarm_actions = el.find("AlarmActions")
    if child_alarm_actions is not None:
        import capo_cloudwatch.types.resource_list

        out["alarm_actions"] = capo_cloudwatch.types.resource_list._deserialize_query(
            child_alarm_actions
        )
    child_insufficient_data_actions = el.find("InsufficientDataActions")
    if child_insufficient_data_actions is not None:
        import capo_cloudwatch.types.resource_list

        out["insufficient_data_actions"] = (
            capo_cloudwatch.types.resource_list._deserialize_query(
                child_insufficient_data_actions
            )
        )
    child_state_value = el.find("StateValue")
    if child_state_value is not None:
        import capo_cloudwatch.types.state_value

        out["state_value"] = capo_cloudwatch.types.state_value._deserialize_query(
            child_state_value
        )
    child_state_reason = el.find("StateReason")
    if child_state_reason is not None:
        out["state_reason"] = str(child_state_reason.text or "")
    child_state_reason_data = el.find("StateReasonData")
    if child_state_reason_data is not None:
        out["state_reason_data"] = str(child_state_reason_data.text or "")
    child_state_updated_timestamp = el.find("StateUpdatedTimestamp")
    if child_state_updated_timestamp is not None:
        import capo_cloudwatch.types.timestamp

        out["state_updated_timestamp"] = (
            capo_cloudwatch.types.timestamp._deserialize_query(
                child_state_updated_timestamp
            )
        )
    child_scheduled_query_configuration = el.find("ScheduledQueryConfiguration")
    if child_scheduled_query_configuration is not None:
        import capo_cloudwatch.types.scheduled_query_configuration

        out["scheduled_query_configuration"] = (
            capo_cloudwatch.types.scheduled_query_configuration._deserialize_query(
                child_scheduled_query_configuration
            )
        )
    child_query_results_to_evaluate = el.find("QueryResultsToEvaluate")
    if child_query_results_to_evaluate is not None:
        out["query_results_to_evaluate"] = int(
            child_query_results_to_evaluate.text or ""
        )
    child_query_results_to_alarm = el.find("QueryResultsToAlarm")
    if child_query_results_to_alarm is not None:
        out["query_results_to_alarm"] = int(child_query_results_to_alarm.text or "")
    child_threshold = el.find("Threshold")
    if child_threshold is not None:
        out["threshold"] = float(child_threshold.text or "")
    child_comparison_operator = el.find("ComparisonOperator")
    if child_comparison_operator is not None:
        import capo_cloudwatch.types.comparison_operator

        out["comparison_operator"] = (
            capo_cloudwatch.types.comparison_operator._deserialize_query(
                child_comparison_operator
            )
        )
    child_treat_missing_data = el.find("TreatMissingData")
    if child_treat_missing_data is not None:
        out["treat_missing_data"] = str(child_treat_missing_data.text or "")
    child_state_transitioned_timestamp = el.find("StateTransitionedTimestamp")
    if child_state_transitioned_timestamp is not None:
        import capo_cloudwatch.types.timestamp

        out["state_transitioned_timestamp"] = (
            capo_cloudwatch.types.timestamp._deserialize_query(
                child_state_transitioned_timestamp
            )
        )
    child_evaluation_state = el.find("EvaluationState")
    if child_evaluation_state is not None:
        import capo_cloudwatch.types.evaluation_state

        out["evaluation_state"] = (
            capo_cloudwatch.types.evaluation_state._deserialize_query(
                child_evaluation_state
            )
        )
    child_action_log_line_count = el.find("ActionLogLineCount")
    if child_action_log_line_count is not None:
        out["action_log_line_count"] = int(child_action_log_line_count.text or "")
    child_action_log_line_role_arn = el.find("ActionLogLineRoleArn")
    if child_action_log_line_role_arn is not None:
        out["action_log_line_role_arn"] = str(child_action_log_line_role_arn.text or "")
    child_warm_up_configuration = el.find("WarmUpConfiguration")
    if child_warm_up_configuration is not None:
        import capo_cloudwatch.types.warm_up_configuration

        out["warm_up_configuration"] = (
            capo_cloudwatch.types.warm_up_configuration._deserialize_query(
                child_warm_up_configuration
            )
        )
    child_action_configuration = el.find("ActionConfiguration")
    if child_action_configuration is not None:
        import capo_cloudwatch.types.action_configuration

        out["action_configuration"] = (
            capo_cloudwatch.types.action_configuration._deserialize_query(
                child_action_configuration
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> LogAlarm:
    out: LogAlarm = {}  # type: ignore[typeddict-item]
    if data.get("AlarmName") is not None:
        out["alarm_name"] = data["AlarmName"]
    if data.get("AlarmArn") is not None:
        out["alarm_arn"] = data["AlarmArn"]
    if data.get("AlarmDescription") is not None:
        out["alarm_description"] = data["AlarmDescription"]
    if data.get("AlarmConfigurationUpdatedTimestamp") is not None:
        import capo_cloudwatch.types.timestamp

        out["alarm_configuration_updated_timestamp"] = (
            capo_cloudwatch.types.timestamp._deserialize_cbor(
                data["AlarmConfigurationUpdatedTimestamp"]
            )
        )
    if data.get("ActionsEnabled") is not None:
        out["actions_enabled"] = data["ActionsEnabled"]
    if data.get("OKActions") is not None:
        import capo_cloudwatch.types.resource_list

        out["ok_actions"] = capo_cloudwatch.types.resource_list._deserialize_cbor(
            data["OKActions"]
        )
    if data.get("AlarmActions") is not None:
        import capo_cloudwatch.types.resource_list

        out["alarm_actions"] = capo_cloudwatch.types.resource_list._deserialize_cbor(
            data["AlarmActions"]
        )
    if data.get("InsufficientDataActions") is not None:
        import capo_cloudwatch.types.resource_list

        out["insufficient_data_actions"] = (
            capo_cloudwatch.types.resource_list._deserialize_cbor(
                data["InsufficientDataActions"]
            )
        )
    if data.get("StateValue") is not None:
        import capo_cloudwatch.types.state_value

        out["state_value"] = capo_cloudwatch.types.state_value._deserialize_cbor(
            data["StateValue"]
        )
    if data.get("StateReason") is not None:
        out["state_reason"] = data["StateReason"]
    if data.get("StateReasonData") is not None:
        out["state_reason_data"] = data["StateReasonData"]
    if data.get("StateUpdatedTimestamp") is not None:
        import capo_cloudwatch.types.timestamp

        out["state_updated_timestamp"] = (
            capo_cloudwatch.types.timestamp._deserialize_cbor(
                data["StateUpdatedTimestamp"]
            )
        )
    if data.get("ScheduledQueryConfiguration") is not None:
        import capo_cloudwatch.types.scheduled_query_configuration

        out["scheduled_query_configuration"] = (
            capo_cloudwatch.types.scheduled_query_configuration._deserialize_cbor(
                data["ScheduledQueryConfiguration"]
            )
        )
    if data.get("QueryResultsToEvaluate") is not None:
        out["query_results_to_evaluate"] = data["QueryResultsToEvaluate"]
    if data.get("QueryResultsToAlarm") is not None:
        out["query_results_to_alarm"] = data["QueryResultsToAlarm"]
    if data.get("Threshold") is not None:
        out["threshold"] = float(data["Threshold"])
    if data.get("ComparisonOperator") is not None:
        import capo_cloudwatch.types.comparison_operator

        out["comparison_operator"] = (
            capo_cloudwatch.types.comparison_operator._deserialize_cbor(
                data["ComparisonOperator"]
            )
        )
    if data.get("TreatMissingData") is not None:
        out["treat_missing_data"] = data["TreatMissingData"]
    if data.get("StateTransitionedTimestamp") is not None:
        import capo_cloudwatch.types.timestamp

        out["state_transitioned_timestamp"] = (
            capo_cloudwatch.types.timestamp._deserialize_cbor(
                data["StateTransitionedTimestamp"]
            )
        )
    if data.get("EvaluationState") is not None:
        import capo_cloudwatch.types.evaluation_state

        out["evaluation_state"] = (
            capo_cloudwatch.types.evaluation_state._deserialize_cbor(
                data["EvaluationState"]
            )
        )
    if data.get("ActionLogLineCount") is not None:
        out["action_log_line_count"] = data["ActionLogLineCount"]
    if data.get("ActionLogLineRoleArn") is not None:
        out["action_log_line_role_arn"] = data["ActionLogLineRoleArn"]
    if data.get("WarmUpConfiguration") is not None:
        import capo_cloudwatch.types.warm_up_configuration

        out["warm_up_configuration"] = (
            capo_cloudwatch.types.warm_up_configuration._deserialize_cbor(
                data["WarmUpConfiguration"]
            )
        )
    if data.get("ActionConfiguration") is not None:
        import capo_cloudwatch.types.action_configuration

        out["action_configuration"] = (
            capo_cloudwatch.types.action_configuration._deserialize_cbor(
                data["ActionConfiguration"]
            )
        )
    return out
