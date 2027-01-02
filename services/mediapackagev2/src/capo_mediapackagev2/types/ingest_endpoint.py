"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#IngestEndpoint``."""

from typing_extensions import NotRequired, TypedDict


class IngestEndpoint(TypedDict, closed=True):
    id: NotRequired["str"]
    """<p>The system-generated unique identifier for the IngestEndpoint.</p>"""
    url: NotRequired["str"]
    """<p>The ingest domain URL where the source stream should be sent.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IngestEndpoint:
    out: IngestEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    return out
