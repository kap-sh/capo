"""Generated from Smithy shape ``com.amazonaws.quicksight#CollectiveConstantEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.constant_type
    import capo_quicksight.types.constant_value_string


class CollectiveConstantEntry(TypedDict, closed=True):
    constant_type: NotRequired["capo_quicksight.types.constant_type.ConstantType"]
    """<p>The <code>ConstantType</code> of a <code>CollectiveConstantEntry</code>.</p>"""
    value: NotRequired[
        "capo_quicksight.types.constant_value_string.ConstantValueString"
    ]
    """<p>The value of a <code>CollectiveConstantEntry</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CollectiveConstantEntry) -> dict:
    out: dict = {}
    if "constant_type" in value:
        import capo_quicksight.types.constant_type

        out["ConstantType"] = capo_quicksight.types.constant_type._serialize_json(
            value["constant_type"]
        )
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_json(data: dict) -> CollectiveConstantEntry:
    out: CollectiveConstantEntry = {}  # type: ignore[typeddict-item]
    if data.get("ConstantType") is not None:
        import capo_quicksight.types.constant_type

        out["constant_type"] = capo_quicksight.types.constant_type._deserialize_json(
            data["ConstantType"]
        )
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
