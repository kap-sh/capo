"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateHubContentPresignedUrlsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.authorized_url_configs
    import capo_sagemaker.types.next_token


class CreateHubContentPresignedUrlsResponse(TypedDict, closed=True):
    authorized_url_configs: NotRequired[
        "capo_sagemaker.types.authorized_url_configs.AuthorizedUrlConfigs"
    ]
    """<p>An array of authorized URL configurations, each containing a presigned URL and its corresponding local file path for proper file organization during download.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token for pagination. If present, indicates that more presigned URLs are available. Use this token in a subsequent request to retrieve additional URLs.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateHubContentPresignedUrlsResponse:
    out: CreateHubContentPresignedUrlsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AuthorizedUrlConfigs") is not None:
        import capo_sagemaker.types.authorized_url_configs

        out["authorized_url_configs"] = (
            capo_sagemaker.types.authorized_url_configs._deserialize_aws_json_1_1(
                data["AuthorizedUrlConfigs"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
