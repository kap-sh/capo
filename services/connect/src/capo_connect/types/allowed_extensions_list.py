"""Generated from Smithy shape ``com.amazonaws.connect#AllowedExtensionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.allowed_extension

AllowedExtensionsList: TypeAlias = list[
    "capo_connect.types.allowed_extension.AllowedExtension"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AllowedExtensionsList) -> list:
    import capo_connect.types.allowed_extension

    out: list = []
    for item in value:
        out.append(capo_connect.types.allowed_extension._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AllowedExtensionsList:
    import capo_connect.types.allowed_extension

    out: AllowedExtensionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.allowed_extension._deserialize_json(item))
    return out
