"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#StartBatchEvaluationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.batch_evaluation_description
    import capo_bedrock_agentcore.types.batch_evaluation_name
    import capo_bedrock_agentcore.types.client_token
    import capo_bedrock_agentcore.types.data_source_config
    import capo_bedrock_agentcore.types.dataset_execution_config
    import capo_bedrock_agentcore.types.evaluation_metadata
    import capo_bedrock_agentcore.types.evaluator_list
    import capo_bedrock_agentcore.types.insight_list
    import capo_bedrock_agentcore.types.kms_key_arn
    import capo_bedrock_agentcore.types.output_config
    import capo_bedrock_agentcore.types.tags_map


class StartBatchEvaluationRequest(TypedDict, closed=True):
    batch_evaluation_name: (
        "capo_bedrock_agentcore.types.batch_evaluation_name.BatchEvaluationName"
    )
    """<p>The name of the batch evaluation. Must be unique within your account.</p>"""
    evaluators: NotRequired["capo_bedrock_agentcore.types.evaluator_list.EvaluatorList"]
    """<p>The list of evaluators to apply during the batch evaluation. Can include both built-in evaluators and custom evaluators. Maximum of 10 evaluators.</p>"""
    insights: NotRequired["capo_bedrock_agentcore.types.insight_list.InsightList"]
    """<p>The list of insight analyses to run against sessions during the batch evaluation. Maximum of 10 insights.</p>"""
    data_source_config: (
        "capo_bedrock_agentcore.types.data_source_config.DataSourceConfig"
    )
    """<p>The data source configuration that specifies where to pull agent session traces from for evaluation.</p>"""
    client_token: NotRequired["capo_bedrock_agentcore.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error.</p>"""
    evaluation_metadata: NotRequired[
        "capo_bedrock_agentcore.types.evaluation_metadata.EvaluationMetadata"
    ]
    """<p>Optional metadata for the evaluation, including session-specific ground truth data and test scenario identifiers.</p>"""
    tags: NotRequired["capo_bedrock_agentcore.types.tags_map.TagsMap"]
    """<p>A map of tag keys and values to associate with the batch evaluation.</p>"""
    kms_key_arn: NotRequired["capo_bedrock_agentcore.types.kms_key_arn.KmsKeyArn"]
    """<p>The ARN of the KMS key used to encrypt evaluation data. If provided, customer data is encrypted at rest with the specified key.</p>"""
    description: NotRequired[
        "capo_bedrock_agentcore.types.batch_evaluation_description.BatchEvaluationDescription"
    ]
    """<p>The description of the batch evaluation.</p>"""
    output_config: NotRequired[
        "capo_bedrock_agentcore.types.output_config.OutputConfig"
    ]
    dataset_execution_config: NotRequired[
        "capo_bedrock_agentcore.types.dataset_execution_config.DatasetExecutionConfig"
    ]
    """<p>The configuration for running the scenarios in a dataset against an agent before evaluating the resulting sessions. When you specify this field, the batch evaluation runs each scenario in the dataset against the agent. It then evaluates the sessions that the agent produces. You must also specify <code>evaluators</code> and a <code>dataSourceConfig</code> that uses <code>cloudWatchLogs</code>. Configure <code>cloudWatchLogs</code> with the service name and log groups that the agent uses for its traces. You can't specify <code>insights</code> or an <code>onlineEvaluationConfigSource</code> data source with this field.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartBatchEvaluationRequest) -> dict:
    out: dict = {}
    out["batchEvaluationName"] = value["batch_evaluation_name"]
    if "evaluators" in value:
        import capo_bedrock_agentcore.types.evaluator_list

        out["evaluators"] = capo_bedrock_agentcore.types.evaluator_list._serialize_json(
            value["evaluators"]
        )
    if "insights" in value:
        import capo_bedrock_agentcore.types.insight_list

        out["insights"] = capo_bedrock_agentcore.types.insight_list._serialize_json(
            value["insights"]
        )
    import capo_bedrock_agentcore.types.data_source_config

    out["dataSourceConfig"] = (
        capo_bedrock_agentcore.types.data_source_config._serialize_json(
            value["data_source_config"]
        )
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "evaluation_metadata" in value:
        import capo_bedrock_agentcore.types.evaluation_metadata

        out["evaluationMetadata"] = (
            capo_bedrock_agentcore.types.evaluation_metadata._serialize_json(
                value["evaluation_metadata"]
            )
        )
    if "tags" in value:
        import capo_bedrock_agentcore.types.tags_map

        out["tags"] = capo_bedrock_agentcore.types.tags_map._serialize_json(
            value["tags"]
        )
    if "kms_key_arn" in value:
        out["kmsKeyArn"] = value["kms_key_arn"]
    if "description" in value:
        out["description"] = value["description"]
    if "output_config" in value:
        import capo_bedrock_agentcore.types.output_config

        out["outputConfig"] = (
            capo_bedrock_agentcore.types.output_config._serialize_json(
                value["output_config"]
            )
        )
    if "dataset_execution_config" in value:
        import capo_bedrock_agentcore.types.dataset_execution_config

        out["datasetExecutionConfig"] = (
            capo_bedrock_agentcore.types.dataset_execution_config._serialize_json(
                value["dataset_execution_config"]
            )
        )
    return out
