"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateActionConnectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.resource_status
    import capo_quicksight.types.status_code


class CreateActionConnectorResponse(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the created action connector.</p>"""
    creation_status: NotRequired["capo_quicksight.types.resource_status.ResourceStatus"]
    """<p>The creation status of the action connector.</p>"""
    action_connector_id: NotRequired["str"]
    """<p>The unique identifier of the created action connector.</p>"""
    request_id: NotRequired["str"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status code of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateActionConnectorResponse:
    out: CreateActionConnectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("CreationStatus") is not None:
        import capo_quicksight.types.resource_status

        out["creation_status"] = (
            capo_quicksight.types.resource_status._deserialize_json(
                data["CreationStatus"]
            )
        )
    if data.get("ActionConnectorId") is not None:
        out["action_connector_id"] = data["ActionConnectorId"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
