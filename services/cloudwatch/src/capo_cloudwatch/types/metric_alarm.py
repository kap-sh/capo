"""Generated from Smithy shape ``com.amazonaws.cloudwatch#MetricAlarm``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.action_configuration
    import capo_cloudwatch.types.actions_enabled
    import capo_cloudwatch.types.alarm_arn
    import capo_cloudwatch.types.alarm_description
    import capo_cloudwatch.types.alarm_name
    import capo_cloudwatch.types.comparison_operator
    import capo_cloudwatch.types.datapoints_to_alarm
    import capo_cloudwatch.types.dimensions
    import capo_cloudwatch.types.evaluate_low_sample_count_percentile
    import capo_cloudwatch.types.evaluation_criteria
    import capo_cloudwatch.types.evaluation_interval
    import capo_cloudwatch.types.evaluation_periods
    import capo_cloudwatch.types.evaluation_state
    import capo_cloudwatch.types.evaluation_window
    import capo_cloudwatch.types.extended_statistic
    import capo_cloudwatch.types.metric_data_queries
    import capo_cloudwatch.types.metric_id
    import capo_cloudwatch.types.metric_name
    import capo_cloudwatch.types.namespace
    import capo_cloudwatch.types.period
    import capo_cloudwatch.types.resource_list
    import capo_cloudwatch.types.standard_unit
    import capo_cloudwatch.types.state_reason
    import capo_cloudwatch.types.state_reason_data
    import capo_cloudwatch.types.state_value
    import capo_cloudwatch.types.statistic
    import capo_cloudwatch.types.threshold
    import capo_cloudwatch.types.timestamp
    import capo_cloudwatch.types.treat_missing_data
    import capo_cloudwatch.types.warm_up_configuration


class MetricAlarm(TypedDict, closed=True):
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
    metric_name: NotRequired["capo_cloudwatch.types.metric_name.MetricName"]
    """<p>The name of the metric associated with the alarm, if this is an alarm based on a single metric.</p>"""
    namespace: NotRequired["capo_cloudwatch.types.namespace.Namespace"]
    """<p>The namespace of the metric associated with the alarm.</p>"""
    statistic: NotRequired["capo_cloudwatch.types.statistic.Statistic"]
    """<p>The statistic for the metric associated with the alarm, other than percentile. For percentile statistics, use <code>ExtendedStatistic</code>.</p>"""
    extended_statistic: NotRequired[
        "capo_cloudwatch.types.extended_statistic.ExtendedStatistic"
    ]
    """<p>The percentile statistic for the metric associated with the alarm. Specify a value between p0.0 and p100.</p>"""
    dimensions: NotRequired["capo_cloudwatch.types.dimensions.Dimensions"]
    """<p>The dimensions for the metric associated with the alarm.</p>"""
    period: NotRequired["capo_cloudwatch.types.period.Period"]
    """<p>The period, in seconds, over which the statistic is applied.</p>"""
    unit: NotRequired["capo_cloudwatch.types.standard_unit.StandardUnit"]
    """<p>The unit of the metric associated with the alarm.</p>"""
    evaluation_periods: NotRequired[
        "capo_cloudwatch.types.evaluation_periods.EvaluationPeriods"
    ]
    """<p>The number of periods over which data is compared to the specified threshold.</p>"""
    datapoints_to_alarm: NotRequired[
        "capo_cloudwatch.types.datapoints_to_alarm.DatapointsToAlarm"
    ]
    """<p>The number of data points that must be breaching to trigger the alarm.</p>"""
    threshold: NotRequired["capo_cloudwatch.types.threshold.Threshold"]
    """<p>The value to compare with the specified statistic.</p>"""
    comparison_operator: NotRequired[
        "capo_cloudwatch.types.comparison_operator.ComparisonOperator"
    ]
    """<p>The arithmetic operation to use when comparing the specified statistic and threshold. The specified statistic value is used as the first operand.</p>"""
    treat_missing_data: NotRequired[
        "capo_cloudwatch.types.treat_missing_data.TreatMissingData"
    ]
    """<p>Sets how this alarm is to handle missing data points. The valid values are <code>breaching</code>, <code>notBreaching</code>, <code>ignore</code>, and <code>missing</code>. For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html#alarms-and-missing-data">Configuring how CloudWatch alarms treat missing data</a>.</p> <p>If this parameter is omitted, the default behavior of <code>missing</code> is used.</p> <note> <p>This parameter is not applicable to PromQL alarms.</p> </note>"""
    evaluate_low_sample_count_percentile: NotRequired[
        "capo_cloudwatch.types.evaluate_low_sample_count_percentile.EvaluateLowSampleCountPercentile"
    ]
    """<p>Used only for alarms based on percentiles. If <code>ignore</code>, the alarm state does not change during periods with too few data points to be statistically significant. If <code>evaluate</code> or this parameter is not used, the alarm is always evaluated and possibly changes state no matter how many data points are available.</p>"""
    metrics: NotRequired["capo_cloudwatch.types.metric_data_queries.MetricDataQueries"]
    """<p>An array of MetricDataQuery structures, used in an alarm based on a metric math expression. Each structure either retrieves a metric or performs a math expression. One item in the Metrics array is the math expression that the alarm watches. This expression by designated by having <code>ReturnData</code> set to true.</p>"""
    threshold_metric_id: NotRequired["capo_cloudwatch.types.metric_id.MetricId"]
    """<p>In an alarm based on an anomaly detection model, this is the ID of the <code>ANOMALY_DETECTION_BAND</code> function used as the threshold for the alarm.</p>"""
    evaluation_state: NotRequired[
        "capo_cloudwatch.types.evaluation_state.EvaluationState"
    ]
    """<p>If the value of this field is <code>PARTIAL_DATA</code>, it indicates that not all the available data was able to be retrieved due to quota limitations. For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Create_Metrics_Insights_Alarm.html">Create alarms on Metrics Insights queries</a>.</p> <p>If the value of this field is <code>EVALUATION_ERROR</code>, it indicates configuration errors in alarm setup that require review and correction. Refer to StateReason field of the alarm for more details.</p> <p>If the value of this field is <code>EVALUATION_FAILURE</code>, it indicates temporary CloudWatch issues. We recommend manual monitoring until the issue is resolved </p>"""
    state_transitioned_timestamp: NotRequired[
        "capo_cloudwatch.types.timestamp.Timestamp"
    ]
    """<p>The date and time that the alarm's <code>StateValue</code> most recently changed.</p>"""
    evaluation_window: NotRequired[
        "capo_cloudwatch.types.evaluation_window.EvaluationWindow"
    ]
    """<p>The evaluation window that the alarm uses to select the range of metric data that it evaluates. This is either a sliding window or a wall clock window. For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-evaluation-window.html">Alarm evaluation windows</a> in the <i>CloudWatch User Guide</i>.</p>"""
    warm_up_configuration: NotRequired[
        "capo_cloudwatch.types.warm_up_configuration.WarmUpConfiguration"
    ]
    """<p>The warm-up configuration for the alarm. A warm-up period delays alarm evaluation after you create or update the alarm. During the warm-up period, the alarm stays in <code>INSUFFICIENT_DATA</code> and does not perform alarm actions.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-warm-up.html">Alarm warm-up periods</a> in the <i>Amazon CloudWatch User Guide</i>.</p>"""
    evaluation_criteria: NotRequired[
        "capo_cloudwatch.types.evaluation_criteria.EvaluationCriteria"
    ]
    """<p>The evaluation criteria for the alarm.</p>"""
    evaluation_interval: NotRequired[
        "capo_cloudwatch.types.evaluation_interval.EvaluationInterval"
    ]
    """<p>The frequency, in seconds, at which the alarm is evaluated.</p>"""
    action_configuration: NotRequired[
        "capo_cloudwatch.types.action_configuration.ActionConfiguration"
    ]
    """<p>Settings that change the content of the notifications and events that the alarm sends when its state changes. These settings apply to the alarm's actions, whichever state triggers them.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> MetricAlarm:
    out: MetricAlarm = {}  # type: ignore[typeddict-item]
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
    if data.get("MetricName") is not None:
        out["metric_name"] = data["MetricName"]
    if data.get("Namespace") is not None:
        out["namespace"] = data["Namespace"]
    if data.get("Statistic") is not None:
        import capo_cloudwatch.types.statistic

        out["statistic"] = capo_cloudwatch.types.statistic._deserialize_aws_json_1_0(
            data["Statistic"]
        )
    if data.get("ExtendedStatistic") is not None:
        out["extended_statistic"] = data["ExtendedStatistic"]
    if data.get("Dimensions") is not None:
        import capo_cloudwatch.types.dimensions

        out["dimensions"] = capo_cloudwatch.types.dimensions._deserialize_aws_json_1_0(
            data["Dimensions"]
        )
    if data.get("Period") is not None:
        out["period"] = data["Period"]
    if data.get("Unit") is not None:
        import capo_cloudwatch.types.standard_unit

        out["unit"] = capo_cloudwatch.types.standard_unit._deserialize_aws_json_1_0(
            data["Unit"]
        )
    if data.get("EvaluationPeriods") is not None:
        out["evaluation_periods"] = data["EvaluationPeriods"]
    if data.get("DatapointsToAlarm") is not None:
        out["datapoints_to_alarm"] = data["DatapointsToAlarm"]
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
    if data.get("EvaluateLowSampleCountPercentile") is not None:
        out["evaluate_low_sample_count_percentile"] = data[
            "EvaluateLowSampleCountPercentile"
        ]
    if data.get("Metrics") is not None:
        import capo_cloudwatch.types.metric_data_queries

        out["metrics"] = (
            capo_cloudwatch.types.metric_data_queries._deserialize_aws_json_1_0(
                data["Metrics"]
            )
        )
    if data.get("ThresholdMetricId") is not None:
        out["threshold_metric_id"] = data["ThresholdMetricId"]
    if data.get("EvaluationState") is not None:
        import capo_cloudwatch.types.evaluation_state

        out["evaluation_state"] = (
            capo_cloudwatch.types.evaluation_state._deserialize_aws_json_1_0(
                data["EvaluationState"]
            )
        )
    if data.get("StateTransitionedTimestamp") is not None:
        import capo_cloudwatch.types.timestamp

        out["state_transitioned_timestamp"] = (
            capo_cloudwatch.types.timestamp._deserialize_aws_json_1_0(
                data["StateTransitionedTimestamp"]
            )
        )
    if data.get("EvaluationWindow") is not None:
        import capo_cloudwatch.types.evaluation_window

        out["evaluation_window"] = (
            capo_cloudwatch.types.evaluation_window._deserialize_aws_json_1_0(
                data["EvaluationWindow"]
            )
        )
    if data.get("WarmUpConfiguration") is not None:
        import capo_cloudwatch.types.warm_up_configuration

        out["warm_up_configuration"] = (
            capo_cloudwatch.types.warm_up_configuration._deserialize_aws_json_1_0(
                data["WarmUpConfiguration"]
            )
        )
    if data.get("EvaluationCriteria") is not None:
        import capo_cloudwatch.types.evaluation_criteria

        out["evaluation_criteria"] = (
            capo_cloudwatch.types.evaluation_criteria._deserialize_aws_json_1_0(
                data["EvaluationCriteria"]
            )
        )
    if data.get("EvaluationInterval") is not None:
        out["evaluation_interval"] = data["EvaluationInterval"]
    if data.get("ActionConfiguration") is not None:
        import capo_cloudwatch.types.action_configuration

        out["action_configuration"] = (
            capo_cloudwatch.types.action_configuration._deserialize_aws_json_1_0(
                data["ActionConfiguration"]
            )
        )
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> MetricAlarm:
    out: MetricAlarm = {}  # type: ignore[typeddict-item]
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
    child_metric_name = el.find("MetricName")
    if child_metric_name is not None:
        out["metric_name"] = str(child_metric_name.text or "")
    child_namespace = el.find("Namespace")
    if child_namespace is not None:
        out["namespace"] = str(child_namespace.text or "")
    child_statistic = el.find("Statistic")
    if child_statistic is not None:
        import capo_cloudwatch.types.statistic

        out["statistic"] = capo_cloudwatch.types.statistic._deserialize_query(
            child_statistic
        )
    child_extended_statistic = el.find("ExtendedStatistic")
    if child_extended_statistic is not None:
        out["extended_statistic"] = str(child_extended_statistic.text or "")
    child_dimensions = el.find("Dimensions")
    if child_dimensions is not None:
        import capo_cloudwatch.types.dimensions

        out["dimensions"] = capo_cloudwatch.types.dimensions._deserialize_query(
            child_dimensions
        )
    child_period = el.find("Period")
    if child_period is not None:
        out["period"] = int(child_period.text or "")
    child_unit = el.find("Unit")
    if child_unit is not None:
        import capo_cloudwatch.types.standard_unit

        out["unit"] = capo_cloudwatch.types.standard_unit._deserialize_query(child_unit)
    child_evaluation_periods = el.find("EvaluationPeriods")
    if child_evaluation_periods is not None:
        out["evaluation_periods"] = int(child_evaluation_periods.text or "")
    child_datapoints_to_alarm = el.find("DatapointsToAlarm")
    if child_datapoints_to_alarm is not None:
        out["datapoints_to_alarm"] = int(child_datapoints_to_alarm.text or "")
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
    child_evaluate_low_sample_count_percentile = el.find(
        "EvaluateLowSampleCountPercentile"
    )
    if child_evaluate_low_sample_count_percentile is not None:
        out["evaluate_low_sample_count_percentile"] = str(
            child_evaluate_low_sample_count_percentile.text or ""
        )
    child_metrics = el.find("Metrics")
    if child_metrics is not None:
        import capo_cloudwatch.types.metric_data_queries

        out["metrics"] = capo_cloudwatch.types.metric_data_queries._deserialize_query(
            child_metrics
        )
    child_threshold_metric_id = el.find("ThresholdMetricId")
    if child_threshold_metric_id is not None:
        out["threshold_metric_id"] = str(child_threshold_metric_id.text or "")
    child_evaluation_state = el.find("EvaluationState")
    if child_evaluation_state is not None:
        import capo_cloudwatch.types.evaluation_state

        out["evaluation_state"] = (
            capo_cloudwatch.types.evaluation_state._deserialize_query(
                child_evaluation_state
            )
        )
    child_state_transitioned_timestamp = el.find("StateTransitionedTimestamp")
    if child_state_transitioned_timestamp is not None:
        import capo_cloudwatch.types.timestamp

        out["state_transitioned_timestamp"] = (
            capo_cloudwatch.types.timestamp._deserialize_query(
                child_state_transitioned_timestamp
            )
        )
    child_evaluation_window = el.find("EvaluationWindow")
    if child_evaluation_window is not None:
        import capo_cloudwatch.types.evaluation_window

        out["evaluation_window"] = (
            capo_cloudwatch.types.evaluation_window._deserialize_query(
                child_evaluation_window
            )
        )
    child_warm_up_configuration = el.find("WarmUpConfiguration")
    if child_warm_up_configuration is not None:
        import capo_cloudwatch.types.warm_up_configuration

        out["warm_up_configuration"] = (
            capo_cloudwatch.types.warm_up_configuration._deserialize_query(
                child_warm_up_configuration
            )
        )
    child_evaluation_criteria = el.find("EvaluationCriteria")
    if child_evaluation_criteria is not None:
        import capo_cloudwatch.types.evaluation_criteria

        out["evaluation_criteria"] = (
            capo_cloudwatch.types.evaluation_criteria._deserialize_query(
                child_evaluation_criteria
            )
        )
    child_evaluation_interval = el.find("EvaluationInterval")
    if child_evaluation_interval is not None:
        out["evaluation_interval"] = int(child_evaluation_interval.text or "")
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
def _deserialize_cbor(data: dict) -> MetricAlarm:
    out: MetricAlarm = {}  # type: ignore[typeddict-item]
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
    if data.get("MetricName") is not None:
        out["metric_name"] = data["MetricName"]
    if data.get("Namespace") is not None:
        out["namespace"] = data["Namespace"]
    if data.get("Statistic") is not None:
        import capo_cloudwatch.types.statistic

        out["statistic"] = capo_cloudwatch.types.statistic._deserialize_cbor(
            data["Statistic"]
        )
    if data.get("ExtendedStatistic") is not None:
        out["extended_statistic"] = data["ExtendedStatistic"]
    if data.get("Dimensions") is not None:
        import capo_cloudwatch.types.dimensions

        out["dimensions"] = capo_cloudwatch.types.dimensions._deserialize_cbor(
            data["Dimensions"]
        )
    if data.get("Period") is not None:
        out["period"] = data["Period"]
    if data.get("Unit") is not None:
        import capo_cloudwatch.types.standard_unit

        out["unit"] = capo_cloudwatch.types.standard_unit._deserialize_cbor(
            data["Unit"]
        )
    if data.get("EvaluationPeriods") is not None:
        out["evaluation_periods"] = data["EvaluationPeriods"]
    if data.get("DatapointsToAlarm") is not None:
        out["datapoints_to_alarm"] = data["DatapointsToAlarm"]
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
    if data.get("EvaluateLowSampleCountPercentile") is not None:
        out["evaluate_low_sample_count_percentile"] = data[
            "EvaluateLowSampleCountPercentile"
        ]
    if data.get("Metrics") is not None:
        import capo_cloudwatch.types.metric_data_queries

        out["metrics"] = capo_cloudwatch.types.metric_data_queries._deserialize_cbor(
            data["Metrics"]
        )
    if data.get("ThresholdMetricId") is not None:
        out["threshold_metric_id"] = data["ThresholdMetricId"]
    if data.get("EvaluationState") is not None:
        import capo_cloudwatch.types.evaluation_state

        out["evaluation_state"] = (
            capo_cloudwatch.types.evaluation_state._deserialize_cbor(
                data["EvaluationState"]
            )
        )
    if data.get("StateTransitionedTimestamp") is not None:
        import capo_cloudwatch.types.timestamp

        out["state_transitioned_timestamp"] = (
            capo_cloudwatch.types.timestamp._deserialize_cbor(
                data["StateTransitionedTimestamp"]
            )
        )
    if data.get("EvaluationWindow") is not None:
        import capo_cloudwatch.types.evaluation_window

        out["evaluation_window"] = (
            capo_cloudwatch.types.evaluation_window._deserialize_cbor(
                data["EvaluationWindow"]
            )
        )
    if data.get("WarmUpConfiguration") is not None:
        import capo_cloudwatch.types.warm_up_configuration

        out["warm_up_configuration"] = (
            capo_cloudwatch.types.warm_up_configuration._deserialize_cbor(
                data["WarmUpConfiguration"]
            )
        )
    if data.get("EvaluationCriteria") is not None:
        import capo_cloudwatch.types.evaluation_criteria

        out["evaluation_criteria"] = (
            capo_cloudwatch.types.evaluation_criteria._deserialize_cbor(
                data["EvaluationCriteria"]
            )
        )
    if data.get("EvaluationInterval") is not None:
        out["evaluation_interval"] = data["EvaluationInterval"]
    if data.get("ActionConfiguration") is not None:
        import capo_cloudwatch.types.action_configuration

        out["action_configuration"] = (
            capo_cloudwatch.types.action_configuration._deserialize_cbor(
                data["ActionConfiguration"]
            )
        )
    return out
