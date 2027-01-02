"""Generated from Smithy shape ``com.amazonaws.ssm#ExecutionPreview``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_ssm.errors import DeserializationError
from capo_ssm.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_ssm.types.automation_execution_preview


class ExecutionPreviewAutomationMember(TypedDict, closed=True):
    Automation: "capo_ssm.types.automation_execution_preview.AutomationExecutionPreview"


ExecutionPreview: TypeAlias = ExecutionPreviewAutomationMember | UnknownUnionMember


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExecutionPreview:
    if data.get("Automation") is not None:
        import capo_ssm.types.automation_execution_preview

        return {
            "Automation": capo_ssm.types.automation_execution_preview._deserialize_aws_json_1_1(
                data["Automation"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ExecutionPreview: no recognized variant key")
