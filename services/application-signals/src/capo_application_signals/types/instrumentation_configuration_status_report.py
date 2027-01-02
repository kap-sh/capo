"""Generated from Smithy shape ``com.amazonaws.applicationsignals#InstrumentationConfigurationStatusReport``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_application_signals.types.dynamic_instrumentation_signal_type
    import capo_application_signals.types.instrumentation_configuration_status
    import capo_application_signals.types.instrumentation_error_cause
    import capo_application_signals.types.instrumentation_type


class InstrumentationConfigurationStatusReport(TypedDict, closed=True):
    instrumentation_type: (
        "capo_application_signals.types.instrumentation_type.InstrumentationType"
    )
    """<p>The type of instrumentation configuration being reported.</p>"""
    signal_type: "capo_application_signals.types.dynamic_instrumentation_signal_type.DynamicInstrumentationSignalType"
    """<p>The telemetry signal type for this instrumentation configuration.</p>"""
    location_hash: "str"
    """<p>The stable hash of the instrumentation location that identifies the configuration being reported.</p>"""
    status: "capo_application_signals.types.instrumentation_configuration_status.InstrumentationConfigurationStatus"
    """<p>The status of the instrumentation configuration: <code>READY</code>, <code>ERROR</code>, <code>ACTIVE</code>, or <code>DISABLED</code>.</p>"""
    time: "datetime.datetime"
    """<p>The timestamp when the status event occurred.</p>"""
    error_cause: NotRequired[
        "capo_application_signals.types.instrumentation_error_cause.InstrumentationErrorCause"
    ]
    """<p>The error cause when the status is <code>ERROR</code>, such as the file or method not being found.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InstrumentationConfigurationStatusReport) -> dict:
    out: dict = {}
    import capo_application_signals.types.instrumentation_type

    out["InstrumentationType"] = (
        capo_application_signals.types.instrumentation_type._serialize_json(
            value["instrumentation_type"]
        )
    )
    import capo_application_signals.types.dynamic_instrumentation_signal_type

    out["SignalType"] = (
        capo_application_signals.types.dynamic_instrumentation_signal_type._serialize_json(
            value["signal_type"]
        )
    )
    out["LocationHash"] = value["location_hash"]
    import capo_application_signals.types.instrumentation_configuration_status

    out["Status"] = (
        capo_application_signals.types.instrumentation_configuration_status._serialize_json(
            value["status"]
        )
    )
    import capo_application_signals.types._prelude.timestamp

    out["Time"] = capo_application_signals.types._prelude.timestamp._serialize_json(
        value["time"]
    )
    if "error_cause" in value:
        import capo_application_signals.types.instrumentation_error_cause

        out["ErrorCause"] = (
            capo_application_signals.types.instrumentation_error_cause._serialize_json(
                value["error_cause"]
            )
        )
    return out
