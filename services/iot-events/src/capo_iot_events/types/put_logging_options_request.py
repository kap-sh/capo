"""Generated from Smithy shape ``com.amazonaws.iotevents#PutLoggingOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.logging_options


class PutLoggingOptionsRequest(TypedDict, closed=True):
    logging_options: "capo_iot_events.types.logging_options.LoggingOptions"
    """<p>The new values of the AWS IoT Events logging options.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutLoggingOptionsRequest) -> dict:
    out: dict = {}
    import capo_iot_events.types.logging_options

    out["loggingOptions"] = capo_iot_events.types.logging_options._serialize_json(
        value["logging_options"]
    )
    return out
