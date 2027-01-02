"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListImageVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.image_versions
    import capo_sagemaker.types.next_token


class ListImageVersionsResponse(TypedDict, closed=True):
    image_versions: NotRequired["capo_sagemaker.types.image_versions.ImageVersions"]
    """<p>A list of versions and their properties.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token for getting the next set of versions, if there are any.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListImageVersionsResponse:
    out: ListImageVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ImageVersions") is not None:
        import capo_sagemaker.types.image_versions

        out["image_versions"] = (
            capo_sagemaker.types.image_versions._deserialize_aws_json_1_1(
                data["ImageVersions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
