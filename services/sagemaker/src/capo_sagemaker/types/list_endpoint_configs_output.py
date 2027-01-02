"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListEndpointConfigsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.endpoint_config_summary_list
    import capo_sagemaker.types.pagination_token


class ListEndpointConfigsOutput(TypedDict, closed=True):
    endpoint_configs: NotRequired[
        "capo_sagemaker.types.endpoint_config_summary_list.EndpointConfigSummaryList"
    ]
    """<p>An array of endpoint configurations.</p>"""
    next_token: NotRequired["capo_sagemaker.types.pagination_token.PaginationToken"]
    """<p> If the response is truncated, SageMaker returns this token. To retrieve the next set of endpoint configurations, use it in the subsequent request </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListEndpointConfigsOutput:
    out: ListEndpointConfigsOutput = {}  # type: ignore[typeddict-item]
    if data.get("EndpointConfigs") is not None:
        import capo_sagemaker.types.endpoint_config_summary_list

        out["endpoint_configs"] = (
            capo_sagemaker.types.endpoint_config_summary_list._deserialize_aws_json_1_1(
                data["EndpointConfigs"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
