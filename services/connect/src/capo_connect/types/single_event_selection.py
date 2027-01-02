"""Generated from Smithy shape ``com.amazonaws.connect#SingleEventSelection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.event_attribute_name
    import capo_connect.types.event_position


class SingleEventSelection(TypedDict, closed=True):
    selected_position: "capo_connect.types.event_position.EventPosition"
    """<p>The position of the related row to keep, in ascending order of <code>PositionAttribute</code>. Valid values: <code>FIRST</code> | <code>LAST</code>.</p>"""
    position_attribute: NotRequired[
        "capo_connect.types.event_attribute_name.EventAttributeName"
    ]
    """<p>The attribute that orders the rows of the related event source. Omit this field, or specify the related event source's default timestamp attribute. If you omit it, the rows are ordered by that default timestamp.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SingleEventSelection) -> dict:
    out: dict = {}
    import capo_connect.types.event_position

    out["SelectedPosition"] = capo_connect.types.event_position._serialize_json(
        value["selected_position"]
    )
    if "position_attribute" in value:
        out["PositionAttribute"] = value["position_attribute"]
    return out


def _deserialize_json(data: dict) -> SingleEventSelection:
    out: SingleEventSelection = {}  # type: ignore[typeddict-item]
    if data.get("SelectedPosition") is not None:
        import capo_connect.types.event_position

        out["selected_position"] = capo_connect.types.event_position._deserialize_json(
            data["SelectedPosition"]
        )
    else:
        import typing

        out["selected_position"] = typing.cast(
            "capo_connect.types.event_position.EventPosition", ""
        )
    if data.get("PositionAttribute") is not None:
        out["position_attribute"] = data["PositionAttribute"]
    return out
