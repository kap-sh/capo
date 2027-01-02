"""Generated from Smithy shape ``com.amazonaws.quicksight#FieldLabelType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.field_id
    import capo_quicksight.types.visibility


class FieldLabelType(TypedDict, closed=True):
    field_id: NotRequired["capo_quicksight.types.field_id.FieldId"]
    """<p>Indicates the field that is targeted by the field label.</p>"""
    visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>The visibility of the field label.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FieldLabelType) -> dict:
    out: dict = {}
    if "field_id" in value:
        out["FieldId"] = value["field_id"]
    if "visibility" in value:
        import capo_quicksight.types.visibility

        out["Visibility"] = capo_quicksight.types.visibility._serialize_json(
            value["visibility"]
        )
    return out


def _deserialize_json(data: dict) -> FieldLabelType:
    out: FieldLabelType = {}  # type: ignore[typeddict-item]
    if data.get("FieldId") is not None:
        out["field_id"] = data["FieldId"]
    if data.get("Visibility") is not None:
        import capo_quicksight.types.visibility

        out["visibility"] = capo_quicksight.types.visibility._deserialize_json(
            data["Visibility"]
        )
    return out
