"""Generated from Smithy shape ``com.amazonaws.iotevents#Input``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.input_configuration
    import capo_iot_events.types.input_definition


class Input(TypedDict, closed=True):
    input_configuration: NotRequired[
        "capo_iot_events.types.input_configuration.InputConfiguration"
    ]
    """<p>Information about the configuration of an input.</p>"""
    input_definition: NotRequired[
        "capo_iot_events.types.input_definition.InputDefinition"
    ]
    """<p>The definition of the input.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Input:
    out: Input = {}  # type: ignore[typeddict-item]
    if data.get("inputConfiguration") is not None:
        import capo_iot_events.types.input_configuration

        out["input_configuration"] = (
            capo_iot_events.types.input_configuration._deserialize_json(
                data["inputConfiguration"]
            )
        )
    if data.get("inputDefinition") is not None:
        import capo_iot_events.types.input_definition

        out["input_definition"] = (
            capo_iot_events.types.input_definition._deserialize_json(
                data["inputDefinition"]
            )
        )
    return out
