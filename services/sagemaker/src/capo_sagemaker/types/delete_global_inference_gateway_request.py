"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeleteGlobalInferenceGatewayRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_identifier


class DeleteGlobalInferenceGatewayRequest(TypedDict, closed=True):
    identifier: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_identifier.GlobalInferenceGatewayIdentifier"
    ]
    """<p>The name, Amazon Resource Name (ARN), or ID of the global inference gateway to delete.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteGlobalInferenceGatewayRequest) -> dict:
    out: dict = {}
    if "identifier" in value:
        out["Identifier"] = value["identifier"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteGlobalInferenceGatewayRequest:
    out: DeleteGlobalInferenceGatewayRequest = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    return out
