"""Generated from Smithy shape ``com.amazonaws.connectcases#FieldItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.field_id
    import capo_connectcases.types.field_name


class FieldItem(TypedDict, closed=True):
    id: "capo_connectcases.types.field_id.FieldId"
    """<p>Unique identifier of a field. In a request, provide <code>id</code> or <code>name</code>, not both.</p>"""
    name: NotRequired["capo_connectcases.types.field_name.FieldName"]
    """<p>The name of the field. In a request, you can provide <code>name</code> instead of <code>id</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FieldItem) -> dict:
    out: dict = {}
    out["id"] = value.get("id", "NULL")
    if "name" in value:
        out["name"] = value["name"]
    return out


def _deserialize_json(data: dict) -> FieldItem:
    out: FieldItem = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = "NULL"
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
