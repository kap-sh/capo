"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#CreateBlueprintResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_bedrock_data_automation.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.blueprint


class CreateBlueprintResponse(TypedDict, closed=True):
    blueprint: "capo_bedrock_data_automation.types.blueprint.Blueprint"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateBlueprintResponse:
    out: CreateBlueprintResponse = {}  # type: ignore[typeddict-item]
    if data.get("blueprint") is not None:
        import capo_bedrock_data_automation.types.blueprint

        out["blueprint"] = (
            capo_bedrock_data_automation.types.blueprint._deserialize_json(
                data["blueprint"]
            )
        )
    else:
        raise DeserializationError("CreateBlueprintResponse.blueprint required")
    return out


def _redact_sensitive(value: CreateBlueprintResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "blueprint" in value:
        import capo_bedrock_data_automation.types.blueprint

        out["blueprint"] = (
            capo_bedrock_data_automation.types.blueprint._redact_sensitive(
                value["blueprint"]
            )
        )
    return out
