"""Generated from Smithy shape ``com.amazonaws.datazone#BusinessNameGenerationConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class BusinessNameGenerationConfiguration(TypedDict, closed=True):
    enabled: NotRequired["bool"]
    """<p>Specifies whether the business name generation is enabled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BusinessNameGenerationConfiguration) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["enabled"] = value["enabled"]
    return out


def _deserialize_json(data: dict) -> BusinessNameGenerationConfiguration:
    out: BusinessNameGenerationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    return out
