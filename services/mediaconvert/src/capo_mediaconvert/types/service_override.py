"""Generated from Smithy shape ``com.amazonaws.mediaconvert#ServiceOverride``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__string


class ServiceOverride(TypedDict, closed=True):
    message: NotRequired["capo_mediaconvert.types.__string.__string"]
    """Details about the service override that MediaConvert has applied."""
    name: NotRequired["capo_mediaconvert.types.__string.__string"]
    """The name of the setting that MediaConvert has applied an override to."""
    override_value: NotRequired["capo_mediaconvert.types.__string.__string"]
    """The current value of the service override that MediaConvert has applied."""
    value: NotRequired["capo_mediaconvert.types.__string.__string"]
    """The value of the setting that you configured, prior to any overrides that MediaConvert has applied."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceOverride:
    out: ServiceOverride = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("overrideValue") is not None:
        out["override_value"] = data["overrideValue"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
