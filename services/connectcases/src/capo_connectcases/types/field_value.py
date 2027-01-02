"""Generated from Smithy shape ``com.amazonaws.connectcases#FieldValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.field_id
    import capo_connectcases.types.field_name
    import capo_connectcases.types.field_value_union


class FieldValue(TypedDict, closed=True):
    id: "capo_connectcases.types.field_id.FieldId"
    """<p>Unique identifier of a field. In a request, provide <code>id</code> or <code>name</code>, not both.</p>"""
    value: "capo_connectcases.types.field_value_union.FieldValueUnion"
    """<p>Union of potential field value types.</p>"""
    name: NotRequired["capo_connectcases.types.field_name.FieldName"]
    """<p>The name of the field. In a request, you can provide <code>name</code> instead of <code>id</code>. In <code>GetCase</code> and <code>SearchCases</code> responses, this is the name of the field.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FieldValue) -> dict:
    out: dict = {}
    out["id"] = value.get("id", "NULL")
    import capo_connectcases.types.field_value_union

    out["value"] = capo_connectcases.types.field_value_union._serialize_json(
        value["value"]
    )
    if "name" in value:
        out["name"] = value["name"]
    return out


def _deserialize_json(data: dict) -> FieldValue:
    out: FieldValue = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = "NULL"
    if data.get("value") is not None:
        import capo_connectcases.types.field_value_union

        out["value"] = capo_connectcases.types.field_value_union._deserialize_json(
            data["value"]
        )
    else:
        out["value"] = {"$unknown": {"name": ""}}
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
