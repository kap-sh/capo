"""Generated from Smithy shape ``com.amazonaws.lambda#LayersListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.description
    import capo_lambda.types.layer_arn
    import capo_lambda.types.layer_name
    import capo_lambda.types.layer_state
    import capo_lambda.types.layer_versions_list_item


class LayersListItem(TypedDict, closed=True):
    layer_name: NotRequired["capo_lambda.types.layer_name.LayerName"]
    """<p>The name of the layer.</p>"""
    layer_arn: NotRequired["capo_lambda.types.layer_arn.LayerArn"]
    """<p>The Amazon Resource Name (ARN) of the function layer.</p>"""
    description: NotRequired["capo_lambda.types.description.Description"]
    """<p>The description of the layer. Not returned for layer versions that have no parent layer.</p>"""
    state: NotRequired["capo_lambda.types.layer_state.LayerState"]
    """<p>The current state of the layer. Possible values are <code>Pending</code>, <code>Active</code>, <code>Failed</code>, and <code>Deleting</code>. Not returned for layer versions that have no parent layer.</p>"""
    latest_matching_version: NotRequired[
        "capo_lambda.types.layer_versions_list_item.LayerVersionsListItem"
    ]
    """<p>The newest version of the layer. Not returned when the layer has no versions or is in the <code>Deleting</code> state.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: LayersListItem) -> dict:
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
    if "latest_matching_version" in value:
        import capo_lambda.types.layer_versions_list_item

        out["LatestMatchingVersion"] = (
            capo_lambda.types.layer_versions_list_item.serialize_json(
                value["latest_matching_version"]
            )
        )
    return out


def deserialize_json(data: dict) -> LayersListItem:
    out: LayersListItem = {}  # type: ignore[typeddict-item]
    if data.get("LayerName") is not None:
        out["layer_name"] = data["LayerName"]
    if data.get("LayerArn") is not None:
        out["layer_arn"] = data["LayerArn"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("State") is not None:
        import capo_lambda.types.layer_state

        out["state"] = capo_lambda.types.layer_state.deserialize_json(data["State"])
    if data.get("LatestMatchingVersion") is not None:
        import capo_lambda.types.layer_versions_list_item

        out["latest_matching_version"] = (
            capo_lambda.types.layer_versions_list_item.deserialize_json(
                data["LatestMatchingVersion"]
            )
        )
    return out
