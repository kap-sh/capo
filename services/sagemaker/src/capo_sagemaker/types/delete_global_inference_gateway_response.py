"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeleteGlobalInferenceGatewayResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_arn
    import capo_sagemaker.types.global_inference_gateway_id
    import capo_sagemaker.types.global_inference_gateway_name


class DeleteGlobalInferenceGatewayResponse(TypedDict, closed=True):
    arn: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_arn.GlobalInferenceGatewayArn"
    ]
    """Set when a global inference gateway was deleted, and for an already-gone one when the Identifier was an ARN or Id."""
    id: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_id.GlobalInferenceGatewayId"
    ]
    """Set when a global inference gateway was deleted, and for an already-gone one when the Identifier was an ARN or Id."""
    name: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_name.GlobalInferenceGatewayName"
    ]
    """Set when a global inference gateway was deleted, and for an already-gone one when the Identifier was a name."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteGlobalInferenceGatewayResponse) -> dict:
    out: dict = {}
    if "arn" in value:
        out["Arn"] = value["arn"]
    if "id" in value:
        out["Id"] = value["id"]
    if "name" in value:
        out["Name"] = value["name"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteGlobalInferenceGatewayResponse:
    out: DeleteGlobalInferenceGatewayResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
