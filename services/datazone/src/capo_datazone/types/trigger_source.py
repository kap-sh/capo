"""Generated from Smithy shape ``com.amazonaws.datazone#TriggerSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.trigger_source_type


class TriggerSource(TypedDict, closed=True):
    type: NotRequired["capo_datazone.types.trigger_source_type.TriggerSourceType"]
    """<p>The type of the trigger source. Valid values are <code>MANUAL</code>, <code>SCHEDULED</code>, and <code>WORKFLOW</code>.</p>"""
    name: NotRequired["str"]
    """<p>The name of the trigger source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TriggerSource) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_datazone.types.trigger_source_type

        out["type"] = capo_datazone.types.trigger_source_type._serialize_json(
            value["type"]
        )
    if "name" in value:
        out["name"] = value["name"]
    return out


def _deserialize_json(data: dict) -> TriggerSource:
    out: TriggerSource = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_datazone.types.trigger_source_type

        out["type"] = capo_datazone.types.trigger_source_type._deserialize_json(
            data["type"]
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
