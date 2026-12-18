"""Generated from Smithy shape ``com.amazonaws.lambda#DeleteLayerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.layer_name_or_arn


class DeleteLayerRequest(TypedDict, closed=True):
    layer_name: "capo_lambda.types.layer_name_or_arn.LayerNameOrArn"
    """<p>The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteLayerRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteLayerRequest:
    out: DeleteLayerRequest = {}  # type: ignore[typeddict-item]
    if data.get("LayerName") is not None:
        out["layer_name"] = data["LayerName"]
    else:
        out["layer_name"] = ""
    return out
