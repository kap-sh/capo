"""Generated from Smithy shape ``com.amazonaws.s3tables#StorageLensConfigurationItem``."""

from typing_extensions import TypedDict


class StorageLensConfigurationItem(TypedDict, closed=True):
    is_enabled: "bool"
    """<p>Specifies whether the feature is enabled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StorageLensConfigurationItem) -> dict:
    out: dict = {}
    out["isEnabled"] = value["is_enabled"]
    return out


def _deserialize_json(data: dict) -> StorageLensConfigurationItem:
    out: StorageLensConfigurationItem = {}  # type: ignore[typeddict-item]
    if data.get("isEnabled") is not None:
        out["is_enabled"] = data["isEnabled"]
    else:
        out["is_enabled"] = False
    return out
