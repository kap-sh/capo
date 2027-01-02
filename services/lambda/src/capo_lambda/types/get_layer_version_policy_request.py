"""Generated from Smithy shape ``com.amazonaws.lambda#GetLayerVersionPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.layer_name_or_arn
    import capo_lambda.types.layer_version_number


class GetLayerVersionPolicyRequest(TypedDict, closed=True):
    layer_name: "capo_lambda.types.layer_name_or_arn.LayerNameOrArn"
    """<p>The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length.</p>"""
    version_number: "capo_lambda.types.layer_version_number.LayerVersionNumber"
    """<p>The version number.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetLayerVersionPolicyRequest) -> dict:
    out: dict = {}
    return out
