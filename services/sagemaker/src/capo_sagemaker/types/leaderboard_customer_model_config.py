"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardCustomerModelConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_candidate_dimension_list
    import capo_sagemaker.types.leaderboard_dataset_arn
    import capo_sagemaker.types.leaderboard_eval_criteria_arn
    import capo_sagemaker.types.leaderboard_model_ref
    import capo_sagemaker.types.leaderboard_prompt_template_arn


class LeaderboardCustomerModelConfig(TypedDict, closed=True):
    model_ref: NotRequired[
        "capo_sagemaker.types.leaderboard_model_ref.LeaderboardModelRef"
    ]
    """<p>A reference to the model that was evaluated, such as the ARN of a SageMaker model package or a model identifier.</p>"""
    dataset_arn: NotRequired[
        "capo_sagemaker.types.leaderboard_dataset_arn.LeaderboardDatasetArn"
    ]
    """<p>The dataset that the candidate was evaluated on. Optional. Specify the ARN of a SageMaker hub content <code>DataSet</code>, or the Amazon S3 URI of the dataset.</p>"""
    eval_criteria_arn: NotRequired[
        "capo_sagemaker.types.leaderboard_eval_criteria_arn.LeaderboardEvalCriteriaArn"
    ]
    """<p>The ARN of the evaluation criteria that the candidate was evaluated with. Specify the ARN of a SageMaker hub content document of type <code>JsonDoc</code>, optionally with its version, for example <code>arn:aws:sagemaker:aa-example-3:111122223333:hub-content/my-hub/JsonDoc/my-criteria/1.0.0</code>. For content in a public hub, the account is <code>aws</code>.</p>"""
    prompt_template_arn: NotRequired[
        "capo_sagemaker.types.leaderboard_prompt_template_arn.LeaderboardPromptTemplateArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the prompt template that you use with the model. Optional. Specify the ARN of a SageMaker hub content document or of an Amazon Bedrock prompt, such as a prompt version ARN.</p>"""
    dimensions: NotRequired[
        "capo_sagemaker.types.leaderboard_candidate_dimension_list.LeaderboardCandidateDimensionList"
    ]
    """<p>Additional key-value pairs that define the candidate, such as the retrieval-augmented generation (RAG) knowledge base, RAG prompt template, and RAG number of results. Dimensions are part of the candidate's identity: two candidates that differ only in their dimensions are distinct candidates. Each key can appear at most once.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LeaderboardCustomerModelConfig) -> dict:
    out: dict = {}
    if "model_ref" in value:
        out["ModelRef"] = value["model_ref"]
    if "dataset_arn" in value:
        out["DatasetArn"] = value["dataset_arn"]
    if "eval_criteria_arn" in value:
        out["EvalCriteriaArn"] = value["eval_criteria_arn"]
    if "prompt_template_arn" in value:
        out["PromptTemplateArn"] = value["prompt_template_arn"]
    if "dimensions" in value:
        import capo_sagemaker.types.leaderboard_candidate_dimension_list

        out["Dimensions"] = (
            capo_sagemaker.types.leaderboard_candidate_dimension_list._serialize_aws_json_1_1(
                value["dimensions"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> LeaderboardCustomerModelConfig:
    out: LeaderboardCustomerModelConfig = {}  # type: ignore[typeddict-item]
    if data.get("ModelRef") is not None:
        out["model_ref"] = data["ModelRef"]
    if data.get("DatasetArn") is not None:
        out["dataset_arn"] = data["DatasetArn"]
    if data.get("EvalCriteriaArn") is not None:
        out["eval_criteria_arn"] = data["EvalCriteriaArn"]
    if data.get("PromptTemplateArn") is not None:
        out["prompt_template_arn"] = data["PromptTemplateArn"]
    if data.get("Dimensions") is not None:
        import capo_sagemaker.types.leaderboard_candidate_dimension_list

        out["dimensions"] = (
            capo_sagemaker.types.leaderboard_candidate_dimension_list._deserialize_aws_json_1_1(
                data["Dimensions"]
            )
        )
    return out
