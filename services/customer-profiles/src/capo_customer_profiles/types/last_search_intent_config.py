"""Generated from Smithy shape ``com.amazonaws.customerprofiles#LastSearchIntentConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.optional_boolean


class LastSearchIntentConfig(TypedDict, closed=True):
    enabled: "capo_customer_profiles.types.optional_boolean.optionalBoolean"
    """<p>Whether the intent type is enabled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LastSearchIntentConfig) -> dict:
    out: dict = {}
    out["Enabled"] = value["enabled"]
    return out


def _deserialize_json(data: dict) -> LastSearchIntentConfig:
    out: LastSearchIntentConfig = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    else:
        out["enabled"] = False
    return out
