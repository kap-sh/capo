"""Generated from Smithy shape ``com.amazonaws.lambda#CreateLayerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.description
    import capo_lambda.types.layer_name_or_arn
    import capo_lambda.types.tags


class CreateLayerRequest(TypedDict, closed=True):
    layer_name: "capo_lambda.types.layer_name_or_arn.LayerNameOrArn"
    """<p>The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length.</p>"""
    description: NotRequired["capo_lambda.types.description.Description"]
    """<p>A description of the layer.</p>"""
    tags: NotRequired["capo_lambda.types.tags.Tags"]
    """<p>A list of tags to apply to the layer.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateLayerRequest) -> dict:
    out: dict = {}
    out["LayerName"] = value["layer_name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "tags" in value:
        import capo_lambda.types.tags

        out["Tags"] = capo_lambda.types.tags._serialize_json(value["tags"])
    return out
