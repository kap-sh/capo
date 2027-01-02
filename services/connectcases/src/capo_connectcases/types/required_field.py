"""Generated from Smithy shape ``com.amazonaws.connectcases#RequiredField``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.field_id
    import capo_connectcases.types.field_name


class RequiredField(TypedDict, closed=True):
    field_id: "capo_connectcases.types.field_id.FieldId"
    """<p>Unique identifier of a field. In a request, provide <code>fieldId</code> or <code>name</code>, not both.</p>"""
    name: NotRequired["capo_connectcases.types.field_name.FieldName"]
    """<p>The name of the field. In a request, you can provide <code>name</code> instead of <code>fieldId</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RequiredField) -> dict:
    out: dict = {}
    out["fieldId"] = value.get("field_id", "NULL")
    if "name" in value:
        out["name"] = value["name"]
    return out


def _deserialize_json(data: dict) -> RequiredField:
    out: RequiredField = {}  # type: ignore[typeddict-item]
    if data.get("fieldId") is not None:
        out["field_id"] = data["fieldId"]
    else:
        out["field_id"] = "NULL"
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
