"""Generated from Smithy shape ``com.amazonaws.lambda#GetLayerVersionByArnRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.layer_version_arn


class GetLayerVersionByArnRequest(TypedDict, closed=True):
    arn: "capo_lambda.types.layer_version_arn.LayerVersionArn"
    """<p>The ARN of the layer version.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetLayerVersionByArnRequest) -> dict:
    out: dict = {}
    return out
