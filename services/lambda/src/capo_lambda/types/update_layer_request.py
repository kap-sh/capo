"""Generated from Smithy shape ``com.amazonaws.lambda#UpdateLayerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.description
    import capo_lambda.types.layer_name_or_arn


class UpdateLayerRequest(TypedDict, closed=True):
    layer_name: "capo_lambda.types.layer_name_or_arn.LayerNameOrArn"
    """<p>The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length.</p>"""
    description: NotRequired["capo_lambda.types.description.Description"]
    """<p>A description of the layer. If you don't specify a description, Lambda keeps the current one. To remove the description, specify an empty string.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateLayerRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["Description"] = value["description"]
    return out


def deserialize_json(data: dict) -> UpdateLayerRequest:
    out: UpdateLayerRequest = {}  # type: ignore[typeddict-item]
    if data.get("LayerName") is not None:
        out["layer_name"] = data["LayerName"]
    else:
        out["layer_name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
