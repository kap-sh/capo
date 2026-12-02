"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateGlobalInferenceGatewayRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_client_token
    import capo_sagemaker.types.global_inference_gateway_execution_role_arn
    import capo_sagemaker.types.global_inference_gateway_members
    import capo_sagemaker.types.global_inference_gateway_name
    import capo_sagemaker.types.global_inference_gateway_routing
    import capo_sagemaker.types.tag_list


class CreateGlobalInferenceGatewayRequest(TypedDict, closed=True):
    name: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_name.GlobalInferenceGatewayName"
    ]
    """<p>The name of the global inference gateway. The name must be unique in your account in the current Region, and is case-sensitive. The name can't be exactly 12 lowercase letters or digits, because the global inference gateway ID uses that format.</p>"""
    routing: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_routing.GlobalInferenceGatewayRouting"
    ]
    """The routing configuration of the global inference gateway. If you omit it, the global inference gateway uses default routing weights."""
    execution_role_arn: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_execution_role_arn.GlobalInferenceGatewayExecutionRoleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the IAM role that the global inference gateway assumes to access your SageMaker HyperPod clusters. The role must be in your account and partition, and you must have <code>iam:PassRole</code> permission for it. You can't change the role after you create the global inference gateway.</p>"""
    gateways: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_members.GlobalInferenceGatewayMembers"
    ]
    """The 1 to 10 in-cluster inference gateways to add to the global inference gateway. A global inference gateway must always have at least one in-cluster inference gateway, so `RemoveInferenceGateway` can't remove the last one."""
    client_token: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_client_token.GlobalInferenceGatewayClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. An idempotent operation completes no more than one time. If you don't specify a client token, the Amazon Web Services SDKs and the Amazon Web Services CLI generate one for you.</p>"""
    tags: NotRequired["capo_sagemaker.types.tag_list.TagList"]
    """<p>Custom tags for managing the global inference gateway as an Amazon Web Services resource. You can add tags to your global inference gateway in the same way you add them in other Amazon Web Services services that support tagging. For more information about tagging Amazon Web Services resources, see <a href="https://docs.aws.amazon.com/tag-editor/latest/userguide/tagging.html">Tagging your Amazon Web Services resources</a> in the <i>Tagging Amazon Web Services Resources User Guide</i>.</p> <p>The global inference gateway doesn't return tags in its responses. To read the tags, use <code>ListTags</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateGlobalInferenceGatewayRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "routing" in value:
        import capo_sagemaker.types.global_inference_gateway_routing

        out["Routing"] = (
            capo_sagemaker.types.global_inference_gateway_routing.serialize_aws_json_1_1(
                value["routing"]
            )
        )
    if "execution_role_arn" in value:
        out["ExecutionRoleArn"] = value["execution_role_arn"]
    if "gateways" in value:
        import capo_sagemaker.types.global_inference_gateway_members

        out["Gateways"] = (
            capo_sagemaker.types.global_inference_gateway_members.serialize_aws_json_1_1(
                value["gateways"]
            )
        )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "tags" in value:
        import capo_sagemaker.types.tag_list

        out["Tags"] = capo_sagemaker.types.tag_list.serialize_aws_json_1_1(
            value["tags"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateGlobalInferenceGatewayRequest:
    out: CreateGlobalInferenceGatewayRequest = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Routing") is not None:
        import capo_sagemaker.types.global_inference_gateway_routing

        out["routing"] = (
            capo_sagemaker.types.global_inference_gateway_routing.deserialize_aws_json_1_1(
                data["Routing"]
            )
        )
    if data.get("ExecutionRoleArn") is not None:
        out["execution_role_arn"] = data["ExecutionRoleArn"]
    if data.get("Gateways") is not None:
        import capo_sagemaker.types.global_inference_gateway_members

        out["gateways"] = (
            capo_sagemaker.types.global_inference_gateway_members.deserialize_aws_json_1_1(
                data["Gateways"]
            )
        )
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("Tags") is not None:
        import capo_sagemaker.types.tag_list

        out["tags"] = capo_sagemaker.types.tag_list.deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out
