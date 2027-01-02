"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#UpdateDataAutomationLibraryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.data_automation_library_arn
    import capo_bedrock_data_automation.types.data_automation_library_status


class UpdateDataAutomationLibraryResponse(TypedDict, closed=True):
    library_arn: NotRequired[
        "capo_bedrock_data_automation.types.data_automation_library_arn.DataAutomationLibraryArn"
    ]
    status: NotRequired[
        "capo_bedrock_data_automation.types.data_automation_library_status.DataAutomationLibraryStatus"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDataAutomationLibraryResponse:
    out: UpdateDataAutomationLibraryResponse = {}  # type: ignore[typeddict-item]
    if data.get("libraryArn") is not None:
        out["library_arn"] = data["libraryArn"]
    if data.get("status") is not None:
        import capo_bedrock_data_automation.types.data_automation_library_status

        out["status"] = (
            capo_bedrock_data_automation.types.data_automation_library_status._deserialize_json(
                data["status"]
            )
        )
    return out
