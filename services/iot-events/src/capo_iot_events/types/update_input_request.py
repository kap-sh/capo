"""Generated from Smithy shape ``com.amazonaws.iotevents#UpdateInputRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.input_definition
    import capo_iot_events.types.input_description
    import capo_iot_events.types.input_name


class UpdateInputRequest(TypedDict, closed=True):
    input_name: "capo_iot_events.types.input_name.InputName"
    """<p>The name of the input you want to update.</p>"""
    input_description: NotRequired[
        "capo_iot_events.types.input_description.InputDescription"
    ]
    """<p>A brief description of the input.</p>"""
    input_definition: "capo_iot_events.types.input_definition.InputDefinition"
    """<p>The definition of the input.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateInputRequest) -> dict:
    out: dict = {}
    if "input_description" in value:
        out["inputDescription"] = value["input_description"]
    import capo_iot_events.types.input_definition

    out["inputDefinition"] = capo_iot_events.types.input_definition._serialize_json(
        value["input_definition"]
    )
    return out
