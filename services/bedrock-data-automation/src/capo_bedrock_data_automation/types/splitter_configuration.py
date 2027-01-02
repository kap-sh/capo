"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#SplitterConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.state


class SplitterConfiguration(TypedDict, closed=True):
    state: NotRequired["capo_bedrock_data_automation.types.state.State"]


# --- restJson1 ser/de ---
def _serialize_json(value: SplitterConfiguration) -> dict:
    out: dict = {}
    if "state" in value:
        import capo_bedrock_data_automation.types.state

        out["state"] = capo_bedrock_data_automation.types.state._serialize_json(
            value["state"]
        )
    return out


def _deserialize_json(data: dict) -> SplitterConfiguration:
    out: SplitterConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("state") is not None:
        import capo_bedrock_data_automation.types.state

        out["state"] = capo_bedrock_data_automation.types.state._deserialize_json(
            data["state"]
        )
    return out
