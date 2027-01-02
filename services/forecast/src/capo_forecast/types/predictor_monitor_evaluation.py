"""Generated from Smithy shape ``com.amazonaws.forecast#PredictorMonitorEvaluation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.arn
    import capo_forecast.types.evaluation_state
    import capo_forecast.types.long
    import capo_forecast.types.message
    import capo_forecast.types.metric_results
    import capo_forecast.types.monitor_data_source
    import capo_forecast.types.predictor_event
    import capo_forecast.types.timestamp


class PredictorMonitorEvaluation(TypedDict, closed=True):
    resource_arn: NotRequired["capo_forecast.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the resource to monitor.</p>"""
    monitor_arn: NotRequired["capo_forecast.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the monitor resource.</p>"""
    evaluation_time: NotRequired["capo_forecast.types.timestamp.Timestamp"]
    """<p>The timestamp that indicates when the monitor evaluation was started. </p>"""
    evaluation_state: NotRequired[
        "capo_forecast.types.evaluation_state.EvaluationState"
    ]
    """<p>The status of the monitor evaluation. The state can be <code>SUCCESS</code> or <code>FAILURE</code>.</p>"""
    window_start_datetime: NotRequired["capo_forecast.types.timestamp.Timestamp"]
    """<p>The timestamp that indicates the start of the window that is used for monitor evaluation.</p>"""
    window_end_datetime: NotRequired["capo_forecast.types.timestamp.Timestamp"]
    """<p>The timestamp that indicates the end of the window that is used for monitor evaluation.</p>"""
    predictor_event: NotRequired["capo_forecast.types.predictor_event.PredictorEvent"]
    """<p>Provides details about a predictor event, such as a retraining.</p>"""
    monitor_data_source: NotRequired[
        "capo_forecast.types.monitor_data_source.MonitorDataSource"
    ]
    """<p>The source of the data the monitor resource used during the evaluation.</p>"""
    metric_results: NotRequired["capo_forecast.types.metric_results.MetricResults"]
    """<p>A list of metrics Forecast calculated when monitoring a predictor. You can compare the value for each metric in the list to the metric's value in the <a>Baseline</a> to see how your predictor's performance is changing.</p>"""
    num_items_evaluated: NotRequired["capo_forecast.types.long.Long"]
    """<p>The number of items considered during the evaluation.</p>"""
    message: NotRequired["capo_forecast.types.message.Message"]
    """<p>Information about any errors that may have occurred during the monitor evaluation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PredictorMonitorEvaluation:
    out: PredictorMonitorEvaluation = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("MonitorArn") is not None:
        out["monitor_arn"] = data["MonitorArn"]
    if data.get("EvaluationTime") is not None:
        import capo_forecast.types.timestamp

        out["evaluation_time"] = (
            capo_forecast.types.timestamp._deserialize_aws_json_1_1(
                data["EvaluationTime"]
            )
        )
    if data.get("EvaluationState") is not None:
        out["evaluation_state"] = data["EvaluationState"]
    if data.get("WindowStartDatetime") is not None:
        import capo_forecast.types.timestamp

        out["window_start_datetime"] = (
            capo_forecast.types.timestamp._deserialize_aws_json_1_1(
                data["WindowStartDatetime"]
            )
        )
    if data.get("WindowEndDatetime") is not None:
        import capo_forecast.types.timestamp

        out["window_end_datetime"] = (
            capo_forecast.types.timestamp._deserialize_aws_json_1_1(
                data["WindowEndDatetime"]
            )
        )
    if data.get("PredictorEvent") is not None:
        import capo_forecast.types.predictor_event

        out["predictor_event"] = (
            capo_forecast.types.predictor_event._deserialize_aws_json_1_1(
                data["PredictorEvent"]
            )
        )
    if data.get("MonitorDataSource") is not None:
        import capo_forecast.types.monitor_data_source

        out["monitor_data_source"] = (
            capo_forecast.types.monitor_data_source._deserialize_aws_json_1_1(
                data["MonitorDataSource"]
            )
        )
    if data.get("MetricResults") is not None:
        import capo_forecast.types.metric_results

        out["metric_results"] = (
            capo_forecast.types.metric_results._deserialize_aws_json_1_1(
                data["MetricResults"]
            )
        )
    if data.get("NumItemsEvaluated") is not None:
        out["num_items_evaluated"] = data["NumItemsEvaluated"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
