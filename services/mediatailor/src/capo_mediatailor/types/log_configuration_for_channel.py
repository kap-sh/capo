"""Generated from Smithy shape ``com.amazonaws.mediatailor#LogConfigurationForChannel``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.log_types


class LogConfigurationForChannel(TypedDict, closed=True):
    log_types: NotRequired["capo_mediatailor.types.log_types.LogTypes"]
    """<p>The log types.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LogConfigurationForChannel:
    out: LogConfigurationForChannel = {}  # type: ignore[typeddict-item]
    if data.get("LogTypes") is not None:
        import capo_mediatailor.types.log_types

        out["log_types"] = capo_mediatailor.types.log_types._deserialize_json(
            data["LogTypes"]
        )
    return out
