"""Generated from Smithy shape ``com.amazonaws.connectcases#CustomInputContent``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.field_value_list


class CustomInputContent(TypedDict, closed=True):
    fields: "capo_connectcases.types.field_value_list.FieldValueList"
    """<p>List of field values for the <code>Custom</code> related item.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomInputContent) -> dict:
    out: dict = {}
    import capo_connectcases.types.field_value_list

    out["fields"] = capo_connectcases.types.field_value_list._serialize_json(
        value["fields"]
    )
    return out
