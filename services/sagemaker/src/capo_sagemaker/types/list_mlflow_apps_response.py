"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListMlflowAppsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.mlflow_app_summaries
    import capo_sagemaker.types.next_token


class ListMlflowAppsResponse(TypedDict, closed=True):
    summaries: NotRequired[
        "capo_sagemaker.types.mlflow_app_summaries.MlflowAppSummaries"
    ]
    """<p>A list of MLflow Apps according to chosen filters.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListMlflowAppsResponse:
    out: ListMlflowAppsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Summaries") is not None:
        import capo_sagemaker.types.mlflow_app_summaries

        out["summaries"] = (
            capo_sagemaker.types.mlflow_app_summaries._deserialize_aws_json_1_1(
                data["Summaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
