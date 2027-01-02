"""Generated from Smithy shape ``com.amazonaws.iot#Configuration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.enabled


class Configuration(TypedDict, closed=True):
    enabled: "capo_iot.types.enabled.Enabled"
    """<p>True to enable the configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Configuration) -> dict:
    out: dict = {}
    out["Enabled"] = value.get("enabled", False)
    return out


def _deserialize_json(data: dict) -> Configuration:
    out: Configuration = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    else:
        out["enabled"] = False
    return out
