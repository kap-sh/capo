"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CreateOnlineEvaluationConfigRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.client_token
    import capo_bedrock_agentcore_control.types.clustering_config
    import capo_bedrock_agentcore_control.types.data_source_config
    import capo_bedrock_agentcore_control.types.evaluation_config_description
    import capo_bedrock_agentcore_control.types.evaluation_config_name
    import capo_bedrock_agentcore_control.types.evaluator_list
    import capo_bedrock_agentcore_control.types.insight_list
    import capo_bedrock_agentcore_control.types.output_config
    import capo_bedrock_agentcore_control.types.role_arn
    import capo_bedrock_agentcore_control.types.rule
    import capo_bedrock_agentcore_control.types.tags_map


class CreateOnlineEvaluationConfigRequest(TypedDict, closed=True):
    client_token: NotRequired[
        "capo_bedrock_agentcore_control.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't specify this field, a value is randomly generated for you. If this token matches a previous request, the service ignores the request, but doesn't return an error. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a>.</p>"""
    online_evaluation_config_name: "capo_bedrock_agentcore_control.types.evaluation_config_name.EvaluationConfigName"
    """<p> The name of the online evaluation configuration. Must be unique within your account. </p>"""
    description: NotRequired[
        "capo_bedrock_agentcore_control.types.evaluation_config_description.EvaluationConfigDescription"
    ]
    """<p> The description of the online evaluation configuration that explains its monitoring purpose and scope. </p>"""
    rule: "capo_bedrock_agentcore_control.types.rule.Rule"
    """<p> The evaluation rule that defines sampling configuration, filters, and session detection settings for the online evaluation. </p>"""
    data_source_config: (
        "capo_bedrock_agentcore_control.types.data_source_config.DataSourceConfig"
    )
    """<p> The data source configuration that specifies CloudWatch log groups and service names to monitor for agent traces. </p>"""
    evaluators: NotRequired[
        "capo_bedrock_agentcore_control.types.evaluator_list.EvaluatorList"
    ]
    """<p> The list of evaluators to apply during online evaluation. Can include both built-in evaluators and custom evaluators created with <code>CreateEvaluator</code>. </p>"""
    insights: NotRequired[
        "capo_bedrock_agentcore_control.types.insight_list.InsightList"
    ]
    """<p>The list of insight types to run against agent sessions.</p>"""
    clustering_config: NotRequired[
        "capo_bedrock_agentcore_control.types.clustering_config.ClusteringConfig"
    ]
    """<p>Configuration for periodic batch evaluation clustering of insight results.</p>"""
    output_config: NotRequired[
        "capo_bedrock_agentcore_control.types.output_config.OutputConfig"
    ]
    evaluation_execution_role_arn: (
        "capo_bedrock_agentcore_control.types.role_arn.RoleArn"
    )
    """<p> The Amazon Resource Name (ARN) of the IAM role that grants permissions to read from CloudWatch logs, write evaluation results, and invoke Amazon Bedrock models for evaluation. If the configuration references evaluators encrypted with a customer managed KMS key, this role must also have <code>kms:Decrypt</code> permission on the KMS key. The service validates this permission at configuration creation time. For more information, see <a href="https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/evaluations-encryption.html">Encryption at rest for AgentCore Evaluations</a>. </p>"""
    enable_on_create: "bool"
    """<p> Whether to enable the online evaluation configuration immediately upon creation. If true, evaluation begins automatically. </p>"""
    tags: NotRequired["capo_bedrock_agentcore_control.types.tags_map.TagsMap"]
    """<p>A map of tag keys and values to assign to an AgentCore Online Evaluation Config. Tags enable you to categorize your resources in different ways, for example, by purpose, owner, or environment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateOnlineEvaluationConfigRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["onlineEvaluationConfigName"] = value["online_evaluation_config_name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_bedrock_agentcore_control.types.rule

    out["rule"] = capo_bedrock_agentcore_control.types.rule._serialize_json(
        value["rule"]
    )
    import capo_bedrock_agentcore_control.types.data_source_config

    out["dataSourceConfig"] = (
        capo_bedrock_agentcore_control.types.data_source_config._serialize_json(
            value["data_source_config"]
        )
    )
    if "evaluators" in value:
        import capo_bedrock_agentcore_control.types.evaluator_list

        out["evaluators"] = (
            capo_bedrock_agentcore_control.types.evaluator_list._serialize_json(
                value["evaluators"]
            )
        )
    if "insights" in value:
        import capo_bedrock_agentcore_control.types.insight_list

        out["insights"] = (
            capo_bedrock_agentcore_control.types.insight_list._serialize_json(
                value["insights"]
            )
        )
    if "clustering_config" in value:
        import capo_bedrock_agentcore_control.types.clustering_config

        out["clusteringConfig"] = (
            capo_bedrock_agentcore_control.types.clustering_config._serialize_json(
                value["clustering_config"]
            )
        )
    if "output_config" in value:
        import capo_bedrock_agentcore_control.types.output_config

        out["outputConfig"] = (
            capo_bedrock_agentcore_control.types.output_config._serialize_json(
                value["output_config"]
            )
        )
    out["evaluationExecutionRoleArn"] = value["evaluation_execution_role_arn"]
    out["enableOnCreate"] = value["enable_on_create"]
    if "tags" in value:
        import capo_bedrock_agentcore_control.types.tags_map

        out["tags"] = capo_bedrock_agentcore_control.types.tags_map._serialize_json(
            value["tags"]
        )
    return out


def _redact_sensitive(value: CreateOnlineEvaluationConfigRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
