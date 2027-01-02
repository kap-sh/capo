"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#AudioStandardGenerativeField``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.audio_standard_generative_field_types
    import capo_bedrock_data_automation.types.state


class AudioStandardGenerativeField(TypedDict, closed=True):
    state: "capo_bedrock_data_automation.types.state.State"
    types: NotRequired[
        "capo_bedrock_data_automation.types.audio_standard_generative_field_types.AudioStandardGenerativeFieldTypes"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: AudioStandardGenerativeField) -> dict:
    out: dict = {}
    import capo_bedrock_data_automation.types.state

    out["state"] = capo_bedrock_data_automation.types.state._serialize_json(
        value["state"]
    )
    if "types" in value:
        import capo_bedrock_data_automation.types.audio_standard_generative_field_types

        out["types"] = (
            capo_bedrock_data_automation.types.audio_standard_generative_field_types._serialize_json(
                value["types"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AudioStandardGenerativeField:
    out: AudioStandardGenerativeField = {}  # type: ignore[typeddict-item]
    if data.get("state") is not None:
        import capo_bedrock_data_automation.types.state

        out["state"] = capo_bedrock_data_automation.types.state._deserialize_json(
            data["state"]
        )
    else:
        import typing

        out["state"] = typing.cast("capo_bedrock_data_automation.types.state.State", "")
    if data.get("types") is not None:
        import capo_bedrock_data_automation.types.audio_standard_generative_field_types

        out["types"] = (
            capo_bedrock_data_automation.types.audio_standard_generative_field_types._deserialize_json(
                data["types"]
            )
        )
    return out
