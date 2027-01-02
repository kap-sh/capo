"""Generated from Smithy shape ``com.amazonaws.appmesh#JsonFormat``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_app_mesh.types.json_format_ref

JsonFormat: TypeAlias = list["capo_app_mesh.types.json_format_ref.JsonFormatRef"]


# --- restJson1 ser/de ---
def _serialize_json(value: JsonFormat) -> list:
    import capo_app_mesh.types.json_format_ref

    out: list = []
    for item in value:
        out.append(capo_app_mesh.types.json_format_ref._serialize_json(item))
    return out


def _deserialize_json(data: list) -> JsonFormat:
    import capo_app_mesh.types.json_format_ref

    out: JsonFormat = []
    for item in data:
        if item is None:
            continue
        out.append(capo_app_mesh.types.json_format_ref._deserialize_json(item))
    return out
