"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateActionConnectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.resource_status
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.status_code


class UpdateActionConnectorResponse(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the updated action connector.</p>"""
    action_connector_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The unique identifier of the updated action connector.</p>"""
    request_id: NotRequired["str"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    update_status: NotRequired["capo_quicksight.types.resource_status.ResourceStatus"]
    """<p>The status of the update operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status code of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateActionConnectorResponse:
    out: UpdateActionConnectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("ActionConnectorId") is not None:
        out["action_connector_id"] = data["ActionConnectorId"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("UpdateStatus") is not None:
        import capo_quicksight.types.resource_status

        out["update_status"] = capo_quicksight.types.resource_status._deserialize_json(
            data["UpdateStatus"]
        )
    return out
