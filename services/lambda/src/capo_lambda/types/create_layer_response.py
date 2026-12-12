"""Generated from Smithy shape ``com.amazonaws.lambda#CreateLayerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.description
    import capo_lambda.types.last_update_status
    import capo_lambda.types.last_update_status_reason
    import capo_lambda.types.layer_arn
    import capo_lambda.types.layer_last_update_status_reason_code
    import capo_lambda.types.layer_name
    import capo_lambda.types.layer_state
    import capo_lambda.types.layer_state_reason_code
    import capo_lambda.types.state_reason
    import capo_lambda.types.timestamp


class CreateLayerResponse(TypedDict, closed=True):
    layer_name: NotRequired["capo_lambda.types.layer_name.LayerName"]
    """<p>The name of the layer.</p>"""
    layer_arn: NotRequired["capo_lambda.types.layer_arn.LayerArn"]
    """<p>The ARN of the layer.</p>"""
    description: NotRequired["capo_lambda.types.description.Description"]
    """<p>The description of the layer.</p>"""
    state: NotRequired["capo_lambda.types.layer_state.LayerState"]
    """<p>The current state of the layer. Possible values are <code>Pending</code>, <code>Active</code>, <code>Failed</code>, and <code>Deleting</code>.</p>"""
    last_modified: NotRequired["capo_lambda.types.timestamp.Timestamp"]
    """<p>The date and time that the layer was last modified.</p>"""
    state_reason: NotRequired["capo_lambda.types.state_reason.StateReason"]
    """<p>The reason for the layer's current state. You get this value only when <code>State</code> is <code>Failed</code>.</p>"""
    state_reason_code: NotRequired[
        "capo_lambda.types.layer_state_reason_code.LayerStateReasonCode"
    ]
    """<p>The reason code for the layer's current state. You get this value only when <code>State</code> is <code>Failed</code>.</p>"""
    last_update_status: NotRequired[
        "capo_lambda.types.last_update_status.LastUpdateStatus"
    ]
    """<p>The status of the last update to the layer. CreateLayer doesn't return this value.</p>"""
    last_update_status_reason: NotRequired[
        "capo_lambda.types.last_update_status_reason.LastUpdateStatusReason"
    ]
    """<p>The reason for the last update to the layer. You get this value only when <code>LastUpdateStatus</code> is <code>Failed</code>.</p>"""
    last_update_status_reason_code: NotRequired[
        "capo_lambda.types.layer_last_update_status_reason_code.LayerLastUpdateStatusReasonCode"
    ]
    """<p>The reason code for the last update to the layer. You get this value only when <code>LastUpdateStatus</code> is <code>Failed</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateLayerResponse) -> dict:
    out: dict = {}
    if "layer_name" in value:
        out["LayerName"] = value["layer_name"]
    if "layer_arn" in value:
        out["LayerArn"] = value["layer_arn"]
    if "description" in value:
        out["Description"] = value["description"]
    if "state" in value:
        import capo_lambda.types.layer_state

        out["State"] = capo_lambda.types.layer_state.serialize_json(value["state"])
    if "last_modified" in value:
        out["LastModified"] = value["last_modified"]
    if "state_reason" in value:
        out["StateReason"] = value["state_reason"]
    if "state_reason_code" in value:
        import capo_lambda.types.layer_state_reason_code

        out["StateReasonCode"] = (
            capo_lambda.types.layer_state_reason_code.serialize_json(
                value["state_reason_code"]
            )
        )
    if "last_update_status" in value:
        import capo_lambda.types.last_update_status

        out["LastUpdateStatus"] = capo_lambda.types.last_update_status.serialize_json(
            value["last_update_status"]
        )
    if "last_update_status_reason" in value:
        out["LastUpdateStatusReason"] = value["last_update_status_reason"]
    if "last_update_status_reason_code" in value:
        import capo_lambda.types.layer_last_update_status_reason_code

        out["LastUpdateStatusReasonCode"] = (
            capo_lambda.types.layer_last_update_status_reason_code.serialize_json(
                value["last_update_status_reason_code"]
            )
        )
    return out


def deserialize_json(data: dict) -> CreateLayerResponse:
    out: CreateLayerResponse = {}  # type: ignore[typeddict-item]
    if data.get("LayerName") is not None:
        out["layer_name"] = data["LayerName"]
    if data.get("LayerArn") is not None:
        out["layer_arn"] = data["LayerArn"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("State") is not None:
        import capo_lambda.types.layer_state

        out["state"] = capo_lambda.types.layer_state.deserialize_json(data["State"])
    if data.get("LastModified") is not None:
        out["last_modified"] = data["LastModified"]
    if data.get("StateReason") is not None:
        out["state_reason"] = data["StateReason"]
    if data.get("StateReasonCode") is not None:
        import capo_lambda.types.layer_state_reason_code

        out["state_reason_code"] = (
            capo_lambda.types.layer_state_reason_code.deserialize_json(
                data["StateReasonCode"]
            )
        )
    if data.get("LastUpdateStatus") is not None:
        import capo_lambda.types.last_update_status

        out["last_update_status"] = (
            capo_lambda.types.last_update_status.deserialize_json(
                data["LastUpdateStatus"]
            )
        )
    if data.get("LastUpdateStatusReason") is not None:
        out["last_update_status_reason"] = data["LastUpdateStatusReason"]
    if data.get("LastUpdateStatusReasonCode") is not None:
        import capo_lambda.types.layer_last_update_status_reason_code

        out["last_update_status_reason_code"] = (
            capo_lambda.types.layer_last_update_status_reason_code.deserialize_json(
                data["LastUpdateStatusReasonCode"]
            )
        )
    return out
