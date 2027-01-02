"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#GetDataAutomationProjectResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_bedrock_data_automation.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.data_automation_project


class GetDataAutomationProjectResponse(TypedDict, closed=True):
    project: "capo_bedrock_data_automation.types.data_automation_project.DataAutomationProject"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataAutomationProjectResponse:
    out: GetDataAutomationProjectResponse = {}  # type: ignore[typeddict-item]
    if data.get("project") is not None:
        import capo_bedrock_data_automation.types.data_automation_project

        out["project"] = (
            capo_bedrock_data_automation.types.data_automation_project._deserialize_json(
                data["project"]
            )
        )
    else:
        raise DeserializationError("GetDataAutomationProjectResponse.project required")
    return out


def _redact_sensitive(value: GetDataAutomationProjectResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "project" in value:
        import capo_bedrock_data_automation.types.data_automation_project

        out["project"] = (
            capo_bedrock_data_automation.types.data_automation_project._redact_sensitive(
                value["project"]
            )
        )
    return out
