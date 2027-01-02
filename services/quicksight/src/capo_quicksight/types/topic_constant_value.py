"""Generated from Smithy shape ``com.amazonaws.quicksight#TopicConstantValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.collective_constant_entry_list
    import capo_quicksight.types.constant_type
    import capo_quicksight.types.constant_value_string


class TopicConstantValue(TypedDict, closed=True):
    constant_type: NotRequired["capo_quicksight.types.constant_type.ConstantType"]
    """<p>The constant type of a <code>TopicConstantValue</code>.</p>"""
    value: NotRequired[
        "capo_quicksight.types.constant_value_string.ConstantValueString"
    ]
    """<p>The value of the <code>TopicConstantValue</code>.</p>"""
    minimum: NotRequired[
        "capo_quicksight.types.constant_value_string.ConstantValueString"
    ]
    """<p>The minimum for the <code>TopicConstantValue</code>.</p>"""
    maximum: NotRequired[
        "capo_quicksight.types.constant_value_string.ConstantValueString"
    ]
    """<p>The maximum for the <code>TopicConstantValue</code>.</p>"""
    value_list: NotRequired[
        "capo_quicksight.types.collective_constant_entry_list.CollectiveConstantEntryList"
    ]
    """<p>The value list of the <code>TopicConstantValue</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TopicConstantValue) -> dict:
    out: dict = {}
    if "constant_type" in value:
        import capo_quicksight.types.constant_type

        out["ConstantType"] = capo_quicksight.types.constant_type._serialize_json(
            value["constant_type"]
        )
    if "value" in value:
        out["Value"] = value["value"]
    if "minimum" in value:
        out["Minimum"] = value["minimum"]
    if "maximum" in value:
        out["Maximum"] = value["maximum"]
    if "value_list" in value:
        import capo_quicksight.types.collective_constant_entry_list

        out["ValueList"] = (
            capo_quicksight.types.collective_constant_entry_list._serialize_json(
                value["value_list"]
            )
        )
    return out


def _deserialize_json(data: dict) -> TopicConstantValue:
    out: TopicConstantValue = {}  # type: ignore[typeddict-item]
    if data.get("ConstantType") is not None:
        import capo_quicksight.types.constant_type

        out["constant_type"] = capo_quicksight.types.constant_type._deserialize_json(
            data["ConstantType"]
        )
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("Minimum") is not None:
        out["minimum"] = data["Minimum"]
    if data.get("Maximum") is not None:
        out["maximum"] = data["Maximum"]
    if data.get("ValueList") is not None:
        import capo_quicksight.types.collective_constant_entry_list

        out["value_list"] = (
            capo_quicksight.types.collective_constant_entry_list._deserialize_json(
                data["ValueList"]
            )
        )
    return out
