"""Generated from Smithy shape ``com.amazonaws.lambda#DeleteLayerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.description
    import capo_lambda.types.layer_arn
    import capo_lambda.types.layer_name
    import capo_lambda.types.layer_state
    import capo_lambda.types.timestamp


class DeleteLayerResponse(TypedDict, closed=True):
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


# --- restJson1 ser/de ---
def serialize_json(value: DeleteLayerResponse) -> dict:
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
    return out


def deserialize_json(data: dict) -> DeleteLayerResponse:
    out: DeleteLayerResponse = {}  # type: ignore[typeddict-item]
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
    return out
