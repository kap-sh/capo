"""Generated from Smithy shape ``com.amazonaws.ssmsap#UpdateApplicationSettingsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.operation_id_list


class UpdateApplicationSettingsOutput(TypedDict, closed=True):
    message: NotRequired["str"]
    """<p>The update message.</p>"""
    operation_ids: NotRequired["capo_ssm_sap.types.operation_id_list.OperationIdList"]
    """<p>The IDs of the operations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateApplicationSettingsOutput:
    out: UpdateApplicationSettingsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("OperationIds") is not None:
        import capo_ssm_sap.types.operation_id_list

        out["operation_ids"] = capo_ssm_sap.types.operation_id_list._deserialize_json(
            data["OperationIds"]
        )
    return out
