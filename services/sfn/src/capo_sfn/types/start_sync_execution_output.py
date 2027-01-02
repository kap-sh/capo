"""Generated from Smithy shape ``com.amazonaws.sfn#StartSyncExecutionOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sfn.types.arn
    import capo_sfn.types.billing_details
    import capo_sfn.types.cloud_watch_events_execution_data_details
    import capo_sfn.types.name
    import capo_sfn.types.sensitive_cause
    import capo_sfn.types.sensitive_data
    import capo_sfn.types.sensitive_error
    import capo_sfn.types.sync_execution_status
    import capo_sfn.types.timestamp
    import capo_sfn.types.trace_header


class StartSyncExecutionOutput(TypedDict, closed=True):
    execution_arn: "capo_sfn.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) that identifies the execution.</p>"""
    state_machine_arn: NotRequired["capo_sfn.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) that identifies the state machine.</p>"""
    name: NotRequired["capo_sfn.types.name.Name"]
    """<p>The name of the execution.</p>"""
    start_date: "capo_sfn.types.timestamp.Timestamp"
    """<p>The date the execution is started.</p>"""
    stop_date: "capo_sfn.types.timestamp.Timestamp"
    """<p>If the execution has already ended, the date the execution stopped.</p>"""
    status: "capo_sfn.types.sync_execution_status.SyncExecutionStatus"
    """<p>The current status of the execution.</p>"""
    error: NotRequired["capo_sfn.types.sensitive_error.SensitiveError"]
    """<p>The error code of the failure.</p>"""
    cause: NotRequired["capo_sfn.types.sensitive_cause.SensitiveCause"]
    """<p>A more detailed explanation of the cause of the failure.</p>"""
    input: NotRequired["capo_sfn.types.sensitive_data.SensitiveData"]
    """<p>The string that contains the JSON input data of the execution. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding.</p>"""
    input_details: NotRequired[
        "capo_sfn.types.cloud_watch_events_execution_data_details.CloudWatchEventsExecutionDataDetails"
    ]
    output: NotRequired["capo_sfn.types.sensitive_data.SensitiveData"]
    """<p>The JSON output data of the execution. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding.</p> <note> <p>This field is set only if the execution succeeds. If the execution fails, this field is null.</p> </note>"""
    output_details: NotRequired[
        "capo_sfn.types.cloud_watch_events_execution_data_details.CloudWatchEventsExecutionDataDetails"
    ]
    trace_header: NotRequired["capo_sfn.types.trace_header.TraceHeader"]
    """<p>The X-Ray trace header that was passed to the execution.</p> <note> <p> For X-Ray traces, all Amazon Web Services services use the <code>X-Amzn-Trace-Id</code> header from the HTTP request. Using the header is the preferred mechanism to identify a trace. <code>StartExecution</code> and <code>StartSyncExecution</code> API operations can also use <code>traceHeader</code> from the body of the request payload. If <b>both</b> sources are provided, Step Functions will use the <b>header value</b> (preferred) over the value in the request body. </p> </note>"""
    billing_details: NotRequired["capo_sfn.types.billing_details.BillingDetails"]
    """<p>An object that describes workflow billing details, including billed duration and memory use.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> StartSyncExecutionOutput:
    out: StartSyncExecutionOutput = {}  # type: ignore[typeddict-item]
    if data.get("executionArn") is not None:
        out["execution_arn"] = data["executionArn"]
    else:
        out["execution_arn"] = ""
    if data.get("stateMachineArn") is not None:
        out["state_machine_arn"] = data["stateMachineArn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("startDate") is not None:
        import capo_sfn.types.timestamp

        out["start_date"] = capo_sfn.types.timestamp._deserialize_aws_json_1_0(
            data["startDate"]
        )
    else:
        import datetime

        out["start_date"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("stopDate") is not None:
        import capo_sfn.types.timestamp

        out["stop_date"] = capo_sfn.types.timestamp._deserialize_aws_json_1_0(
            data["stopDate"]
        )
    else:
        import datetime

        out["stop_date"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("status") is not None:
        import capo_sfn.types.sync_execution_status

        out["status"] = capo_sfn.types.sync_execution_status._deserialize_aws_json_1_0(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_sfn.types.sync_execution_status.SyncExecutionStatus", ""
        )
    if data.get("error") is not None:
        out["error"] = data["error"]
    if data.get("cause") is not None:
        out["cause"] = data["cause"]
    if data.get("input") is not None:
        out["input"] = data["input"]
    if data.get("inputDetails") is not None:
        import capo_sfn.types.cloud_watch_events_execution_data_details

        out["input_details"] = (
            capo_sfn.types.cloud_watch_events_execution_data_details._deserialize_aws_json_1_0(
                data["inputDetails"]
            )
        )
    if data.get("output") is not None:
        out["output"] = data["output"]
    if data.get("outputDetails") is not None:
        import capo_sfn.types.cloud_watch_events_execution_data_details

        out["output_details"] = (
            capo_sfn.types.cloud_watch_events_execution_data_details._deserialize_aws_json_1_0(
                data["outputDetails"]
            )
        )
    if data.get("traceHeader") is not None:
        out["trace_header"] = data["traceHeader"]
    if data.get("billingDetails") is not None:
        import capo_sfn.types.billing_details

        out["billing_details"] = (
            capo_sfn.types.billing_details._deserialize_aws_json_1_0(
                data["billingDetails"]
            )
        )
    return out


def _redact_sensitive(value: StartSyncExecutionOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "error" in value:
        out["error"] = "*** Sensitive Data Redacted ***"
    if "cause" in value:
        out["cause"] = "*** Sensitive Data Redacted ***"
    if "input" in value:
        out["input"] = "*** Sensitive Data Redacted ***"
    if "output" in value:
        out["output"] = "*** Sensitive Data Redacted ***"
    return out
