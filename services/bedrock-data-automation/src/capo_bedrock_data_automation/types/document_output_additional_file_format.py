"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#DocumentOutputAdditionalFileFormat``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.state


class DocumentOutputAdditionalFileFormat(TypedDict, closed=True):
    state: "capo_bedrock_data_automation.types.state.State"


# --- restJson1 ser/de ---
def _serialize_json(value: DocumentOutputAdditionalFileFormat) -> dict:
    out: dict = {}
    import capo_bedrock_data_automation.types.state

    out["state"] = capo_bedrock_data_automation.types.state._serialize_json(
        value["state"]
    )
    return out


def _deserialize_json(data: dict) -> DocumentOutputAdditionalFileFormat:
    out: DocumentOutputAdditionalFileFormat = {}  # type: ignore[typeddict-item]
    if data.get("state") is not None:
        import capo_bedrock_data_automation.types.state

        out["state"] = capo_bedrock_data_automation.types.state._deserialize_json(
            data["state"]
        )
    else:
        import typing

        out["state"] = typing.cast("capo_bedrock_data_automation.types.state.State", "")
    return out
