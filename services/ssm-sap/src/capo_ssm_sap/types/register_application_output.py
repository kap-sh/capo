"""Generated from Smithy shape ``com.amazonaws.ssmsap#RegisterApplicationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.application
    import capo_ssm_sap.types.operation_id


class RegisterApplicationOutput(TypedDict, closed=True):
    application: NotRequired["capo_ssm_sap.types.application.Application"]
    """<p>The application registered with AWS Systems Manager for SAP.</p>"""
    operation_id: NotRequired["capo_ssm_sap.types.operation_id.OperationId"]
    """<p>The ID of the operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterApplicationOutput:
    out: RegisterApplicationOutput = {}  # type: ignore[typeddict-item]
    if data.get("Application") is not None:
        import capo_ssm_sap.types.application

        out["application"] = capo_ssm_sap.types.application._deserialize_json(
            data["Application"]
        )
    if data.get("OperationId") is not None:
        out["operation_id"] = data["OperationId"]
    return out
