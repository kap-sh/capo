"""Generated from Smithy shape ``com.amazonaws.apiportal#Contents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.section

Contents: TypeAlias = list["capo_apiportal.types.section.Section"]


# --- restJson1 ser/de ---
def _serialize_json(value: Contents) -> list:
    import capo_apiportal.types.section

    out: list = []
    for item in value:
        out.append(capo_apiportal.types.section._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Contents:
    import capo_apiportal.types.section

    out: Contents = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apiportal.types.section._deserialize_json(item))
    return out
