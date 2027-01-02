"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListStudioLifecycleConfigsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.studio_lifecycle_configs_list


class ListStudioLifecycleConfigsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results.</p>"""
    studio_lifecycle_configs: NotRequired[
        "capo_sagemaker.types.studio_lifecycle_configs_list.StudioLifecycleConfigsList"
    ]
    """<p>A list of Lifecycle Configurations and their properties.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListStudioLifecycleConfigsResponse:
    out: ListStudioLifecycleConfigsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("StudioLifecycleConfigs") is not None:
        import capo_sagemaker.types.studio_lifecycle_configs_list

        out["studio_lifecycle_configs"] = (
            capo_sagemaker.types.studio_lifecycle_configs_list._deserialize_aws_json_1_1(
                data["StudioLifecycleConfigs"]
            )
        )
    return out
