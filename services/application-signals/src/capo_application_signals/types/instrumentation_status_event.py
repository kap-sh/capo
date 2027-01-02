"""Generated from Smithy shape ``com.amazonaws.applicationsignals#InstrumentationStatusEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_application_signals.types.instrumentation_error_cause


class InstrumentationStatusEvent(TypedDict, closed=True):
    time: "datetime.datetime"
    """<p>The time when the status was reported, rounded to the nearest minute.</p>"""
    error_cause: NotRequired[
        "capo_application_signals.types.instrumentation_error_cause.InstrumentationErrorCause"
    ]
    """<p>The error cause when the status is <code>ERROR</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InstrumentationStatusEvent:
    out: InstrumentationStatusEvent = {}  # type: ignore[typeddict-item]
    if data.get("Time") is not None:
        import capo_application_signals.types._prelude.timestamp

        out["time"] = (
            capo_application_signals.types._prelude.timestamp._deserialize_json(
                data["Time"]
            )
        )
    else:
        import datetime

        out["time"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("ErrorCause") is not None:
        import capo_application_signals.types.instrumentation_error_cause

        out["error_cause"] = (
            capo_application_signals.types.instrumentation_error_cause._deserialize_json(
                data["ErrorCause"]
            )
        )
    return out
