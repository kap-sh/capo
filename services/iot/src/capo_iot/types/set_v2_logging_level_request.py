"""Generated from Smithy shape ``com.amazonaws.iot#SetV2LoggingLevelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.log_level
    import capo_iot.types.log_target


class SetV2LoggingLevelRequest(TypedDict, closed=True):
    log_target: "capo_iot.types.log_target.LogTarget"
    """<p>The log target.</p>"""
    log_level: "capo_iot.types.log_level.LogLevel"
    """<p>The log level.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SetV2LoggingLevelRequest) -> dict:
    out: dict = {}
    import capo_iot.types.log_target

    out["logTarget"] = capo_iot.types.log_target._serialize_json(value["log_target"])
    import capo_iot.types.log_level

    out["logLevel"] = capo_iot.types.log_level._serialize_json(value["log_level"])
    return out
