"""Generated from Smithy shape ``com.amazonaws.mediatailor#ConfigureLogsForChannelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__string
    import capo_mediatailor.types.log_types


class ConfigureLogsForChannelResponse(TypedDict, closed=True):
    channel_name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The name of the channel.</p>"""
    log_types: NotRequired["capo_mediatailor.types.log_types.LogTypes"]
    """<p>The types of logs collected.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConfigureLogsForChannelResponse:
    out: ConfigureLogsForChannelResponse = {}  # type: ignore[typeddict-item]
    if data.get("ChannelName") is not None:
        out["channel_name"] = data["ChannelName"]
    if data.get("LogTypes") is not None:
        import capo_mediatailor.types.log_types

        out["log_types"] = capo_mediatailor.types.log_types._deserialize_json(
            data["LogTypes"]
        )
    return out
