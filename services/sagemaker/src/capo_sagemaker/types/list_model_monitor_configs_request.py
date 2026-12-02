"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListModelMonitorConfigsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.model_monitor_target_name
    import capo_sagemaker.types.model_monitor_target_type
    import capo_sagemaker.types.next_token


class ListModelMonitorConfigsRequest(TypedDict, closed=True):
    target_type: NotRequired[
        "capo_sagemaker.types.model_monitor_target_type.ModelMonitorTargetType"
    ]
    """<p>The type of the target whose model monitor configurations you want to list.</p>"""
    target_name: NotRequired[
        "capo_sagemaker.types.model_monitor_target_name.ModelMonitorTargetName"
    ]
    """<p>The name of the target whose model monitor configurations you want to list: the endpoint name or the Amazon Bedrock model ID, depending on <code>TargetType</code>.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous response was truncated, you receive this token. To get the next set of results, use it in your next request.</p>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in the response.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListModelMonitorConfigsRequest) -> dict:
    out: dict = {}
    if "target_type" in value:
        import capo_sagemaker.types.model_monitor_target_type

        out["TargetType"] = (
            capo_sagemaker.types.model_monitor_target_type.serialize_aws_json_1_1(
                value["target_type"]
            )
        )
    if "target_name" in value:
        out["TargetName"] = value["target_name"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListModelMonitorConfigsRequest:
    out: ListModelMonitorConfigsRequest = {}  # type: ignore[typeddict-item]
    if data.get("TargetType") is not None:
        import capo_sagemaker.types.model_monitor_target_type

        out["target_type"] = (
            capo_sagemaker.types.model_monitor_target_type.deserialize_aws_json_1_1(
                data["TargetType"]
            )
        )
    if data.get("TargetName") is not None:
        out["target_name"] = data["TargetName"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    return out
