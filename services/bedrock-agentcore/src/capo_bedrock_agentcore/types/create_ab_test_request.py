"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#CreateABTestRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.ab_test_description
    import capo_bedrock_agentcore.types.ab_test_evaluation_config
    import capo_bedrock_agentcore.types.ab_test_name
    import capo_bedrock_agentcore.types.client_token
    import capo_bedrock_agentcore.types.gateway_arn
    import capo_bedrock_agentcore.types.gateway_filter
    import capo_bedrock_agentcore.types.role_arn
    import capo_bedrock_agentcore.types.tags_map
    import capo_bedrock_agentcore.types.variant_list


class CreateABTestRequest(TypedDict, closed=True):
    name: "capo_bedrock_agentcore.types.ab_test_name.ABTestName"
    """<p>The name of the A/B test. Must be unique within your account.</p>"""
    description: NotRequired[
        "capo_bedrock_agentcore.types.ab_test_description.ABTestDescription"
    ]
    """<p>The description of the A/B test.</p>"""
    gateway_arn: "capo_bedrock_agentcore.types.gateway_arn.GatewayArn"
    """<p>The Amazon Resource Name (ARN) of the gateway to use for traffic splitting.</p>"""
    variants: "capo_bedrock_agentcore.types.variant_list.VariantList"
    """<p>The list of variants for the A/B test. Must contain exactly two variants: a control (C) and a treatment (T1), each with a configuration bundle or target reference and a traffic weight.</p>"""
    gateway_filter: NotRequired[
        "capo_bedrock_agentcore.types.gateway_filter.GatewayFilter"
    ]
    """<p>Optional filter to restrict which gateway target paths are included in the A/B test.</p>"""
    evaluation_config: (
        "capo_bedrock_agentcore.types.ab_test_evaluation_config.ABTestEvaluationConfig"
    )
    """<p>The evaluation configuration specifying which online evaluation configurations to use for measuring variant performance.</p>"""
    role_arn: "capo_bedrock_agentcore.types.role_arn.RoleArn"
    """<p>The IAM role ARN that grants permissions for the A/B test to access gateway and evaluation resources.</p>"""
    enable_on_create: NotRequired["bool"]
    """<p>Whether to enable the A/B test immediately upon creation. If true, traffic splitting begins automatically.</p>"""
    client_token: NotRequired["capo_bedrock_agentcore.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error.</p>"""
    tags: NotRequired["capo_bedrock_agentcore.types.tags_map.TagsMap"]
    """<p>A map of tag keys and values to associate with the A/B test.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateABTestRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    out["gatewayArn"] = value["gateway_arn"]
    import capo_bedrock_agentcore.types.variant_list

    out["variants"] = capo_bedrock_agentcore.types.variant_list._serialize_json(
        value["variants"]
    )
    if "gateway_filter" in value:
        import capo_bedrock_agentcore.types.gateway_filter

        out["gatewayFilter"] = (
            capo_bedrock_agentcore.types.gateway_filter._serialize_json(
                value["gateway_filter"]
            )
        )
    import capo_bedrock_agentcore.types.ab_test_evaluation_config

    out["evaluationConfig"] = (
        capo_bedrock_agentcore.types.ab_test_evaluation_config._serialize_json(
            value["evaluation_config"]
        )
    )
    out["roleArn"] = value["role_arn"]
    if "enable_on_create" in value:
        out["enableOnCreate"] = value["enable_on_create"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_bedrock_agentcore.types.tags_map

        out["tags"] = capo_bedrock_agentcore.types.tags_map._serialize_json(
            value["tags"]
        )
    return out
