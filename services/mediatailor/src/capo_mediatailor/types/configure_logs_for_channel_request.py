"""Generated from Smithy shape ``com.amazonaws.mediatailor#ConfigureLogsForChannelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__string
    import capo_mediatailor.types.log_types


class ConfigureLogsForChannelRequest(TypedDict, closed=True):
    channel_name: "capo_mediatailor.types.__string.__string"
    """<p>The name of the channel.</p>"""
    log_types: "capo_mediatailor.types.log_types.LogTypes"
    """<p>The types of logs to collect.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConfigureLogsForChannelRequest) -> dict:
    out: dict = {}
    out["ChannelName"] = value["channel_name"]
    import capo_mediatailor.types.log_types

    out["LogTypes"] = capo_mediatailor.types.log_types._serialize_json(
        value["log_types"]
    )
    return out
