"""Generated from Smithy shape ``com.amazonaws.iot#LogTargetConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.log_level
    import capo_iot.types.log_target


class LogTargetConfiguration(TypedDict, closed=True):
    log_target: NotRequired["capo_iot.types.log_target.LogTarget"]
    """<p>A log target</p>"""
    log_level: NotRequired["capo_iot.types.log_level.LogLevel"]
    """<p>The logging level.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LogTargetConfiguration:
    out: LogTargetConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("logTarget") is not None:
        import capo_iot.types.log_target

        out["log_target"] = capo_iot.types.log_target._deserialize_json(
            data["logTarget"]
        )
    if data.get("logLevel") is not None:
        import capo_iot.types.log_level

        out["log_level"] = capo_iot.types.log_level._deserialize_json(data["logLevel"])
    return out
