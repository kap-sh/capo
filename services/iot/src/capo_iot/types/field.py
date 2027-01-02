"""Generated from Smithy shape ``com.amazonaws.iot#Field``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.field_name
    import capo_iot.types.field_type


class Field(TypedDict, closed=True):
    name: NotRequired["capo_iot.types.field_name.FieldName"]
    """<p>The name of the field.</p>"""
    type: NotRequired["capo_iot.types.field_type.FieldType"]
    """<p>The data type of the field.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Field) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "type" in value:
        import capo_iot.types.field_type

        out["type"] = capo_iot.types.field_type._serialize_json(value["type"])
    return out


def _deserialize_json(data: dict) -> Field:
    out: Field = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("type") is not None:
        import capo_iot.types.field_type

        out["type"] = capo_iot.types.field_type._deserialize_json(data["type"])
    return out
