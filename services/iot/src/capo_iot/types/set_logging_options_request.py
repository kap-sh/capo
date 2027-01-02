"""Generated from Smithy shape ``com.amazonaws.iot#SetLoggingOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.logging_options_payload


class SetLoggingOptionsRequest(TypedDict, closed=True):
    logging_options_payload: (
        "capo_iot.types.logging_options_payload.LoggingOptionsPayload"
    )
    """<p>The logging options payload.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SetLoggingOptionsRequest) -> dict:
    out: dict = {}
    import capo_iot.types.logging_options_payload

    out["loggingOptionsPayload"] = (
        capo_iot.types.logging_options_payload._serialize_json(
            value["logging_options_payload"]
        )
    )
    return out
