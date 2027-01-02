"""Generated from Smithy shape ``com.amazonaws.mq#ConfigurationRevision``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__integer
    import capo_mq.types.__string
    import capo_mq.types.__timestamp_iso8601


class ConfigurationRevision(TypedDict, closed=True):
    created: NotRequired["capo_mq.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>Required. The date and time of the configuration revision.</p>"""
    description: NotRequired["capo_mq.types.__string.__string"]
    """<p>The description of the configuration revision.</p>"""
    revision: NotRequired["capo_mq.types.__integer.__integer"]
    """<p>Required. The revision number of the configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConfigurationRevision:
    out: ConfigurationRevision = {}  # type: ignore[typeddict-item]
    if data.get("created") is not None:
        import capo_mq.types.__timestamp_iso8601

        out["created"] = capo_mq.types.__timestamp_iso8601._deserialize_json(
            data["created"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    return out
