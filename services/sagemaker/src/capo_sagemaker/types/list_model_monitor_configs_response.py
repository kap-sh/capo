"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListModelMonitorConfigsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_monitor_config_summary_list
    import capo_sagemaker.types.next_token


class ListModelMonitorConfigsResponse(TypedDict, closed=True):
    model_monitor_config_summaries: NotRequired[
        "capo_sagemaker.types.model_monitor_config_summary_list.ModelMonitorConfigSummaryList"
    ]
    """<p>A list of summaries of the model monitor configurations.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker AI returns this token. To get the next set of results, use it in your next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListModelMonitorConfigsResponse:
    out: ListModelMonitorConfigsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelMonitorConfigSummaries") is not None:
        import capo_sagemaker.types.model_monitor_config_summary_list

        out["model_monitor_config_summaries"] = (
            capo_sagemaker.types.model_monitor_config_summary_list._deserialize_aws_json_1_1(
                data["ModelMonitorConfigSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
