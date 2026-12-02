"""Generated from Smithy shape ``com.amazonaws.sagemaker#RemoveInferenceGatewayResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_arn
    import capo_sagemaker.types.global_inference_gateway_id
    import capo_sagemaker.types.global_inference_gateway_member
    import capo_sagemaker.types.global_inference_gateway_member_status
    import capo_sagemaker.types.global_inference_gateway_name


class RemoveInferenceGatewayResponse(TypedDict, closed=True):
    arn: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_arn.GlobalInferenceGatewayArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the global inference gateway.</p>"""
    id: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_id.GlobalInferenceGatewayId"
    ]
    """<p>The ID of the global inference gateway.</p>"""
    name: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_name.GlobalInferenceGatewayName"
    ]
    """<p>The name of the global inference gateway.</p>"""
    gateway: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_member.GlobalInferenceGatewayMember"
    ]
    """<p>The in-cluster inference gateway that you removed.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_member_status.GlobalInferenceGatewayMemberStatus"
    ]
    """The status of the in-cluster inference gateway in the global inference gateway. This value is absent if the in-cluster inference gateway wasn't in the global inference gateway."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RemoveInferenceGatewayResponse) -> dict:
    out: dict = {}
    if "arn" in value:
        out["Arn"] = value["arn"]
    if "id" in value:
        out["Id"] = value["id"]
    if "name" in value:
        out["Name"] = value["name"]
    if "gateway" in value:
        import capo_sagemaker.types.global_inference_gateway_member

        out["Gateway"] = (
            capo_sagemaker.types.global_inference_gateway_member.serialize_aws_json_1_1(
                value["gateway"]
            )
        )
    if "status" in value:
        import capo_sagemaker.types.global_inference_gateway_member_status

        out["Status"] = (
            capo_sagemaker.types.global_inference_gateway_member_status.serialize_aws_json_1_1(
                value["status"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> RemoveInferenceGatewayResponse:
    out: RemoveInferenceGatewayResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Gateway") is not None:
        import capo_sagemaker.types.global_inference_gateway_member

        out["gateway"] = (
            capo_sagemaker.types.global_inference_gateway_member.deserialize_aws_json_1_1(
                data["Gateway"]
            )
        )
    if data.get("Status") is not None:
        import capo_sagemaker.types.global_inference_gateway_member_status

        out["status"] = (
            capo_sagemaker.types.global_inference_gateway_member_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    return out
