"""Generated from Smithy shape ``com.amazonaws.medialive#ChannelEngineVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.__timestamp_iso8601


class ChannelEngineVersionResponse(TypedDict, closed=True):
    expiration_date: NotRequired[
        "capo_medialive.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """The UTC time when the version expires."""
    version: NotRequired["capo_medialive.types.__string.__string"]
    """The build identifier for this version of the channel version."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChannelEngineVersionResponse:
    out: ChannelEngineVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("expirationDate") is not None:
        import capo_medialive.types.__timestamp_iso8601

        out["expiration_date"] = (
            capo_medialive.types.__timestamp_iso8601._deserialize_json(
                data["expirationDate"]
            )
        )
    if data.get("version") is not None:
        out["version"] = data["version"]
    return out
