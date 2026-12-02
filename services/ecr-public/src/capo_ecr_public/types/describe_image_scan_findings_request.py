"""Generated from Smithy shape ``com.amazonaws.ecrpublic#DescribeImageScanFindingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ecr_public.errors import DeserializationError

if TYPE_CHECKING:
    import capo_ecr_public.types.hundred_max_results
    import capo_ecr_public.types.image_identifier
    import capo_ecr_public.types.next_token
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_type


class DescribeImageScanFindingsRequest(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID that's associated with the public registry that contains the repository where the image is. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>"""
    repository_name: "capo_ecr_public.types.repository_name.RepositoryName"
    """<p>The repository that contains the image to describe scan findings for.</p>"""
    repository_type: NotRequired["capo_ecr_public.types.repository_type.RepositoryType"]
    """<p>The type of the repository. Currently, image scanning is supported only for premium repositories, so you must specify <code>PREMIUM</code>. If you don't specify a type, Amazon ECR uses <code>FREE</code>, and the request fails with <code>ValidationException</code>.</p>"""
    image_id: "capo_ecr_public.types.image_identifier.ImageIdentifier"
    """<p>The image ID of the image to describe scan findings for.</p>"""
    next_token: NotRequired["capo_ecr_public.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> value that's returned from a previous paginated <code>DescribeImageScanFindings</code> request where you used <code>maxResults</code> and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. If there are no more results to return, this value is <code>null</code>.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>"""
    max_results: NotRequired[
        "capo_ecr_public.types.hundred_max_results.HundredMaxResults"
    ]
    """<p>The maximum number of results that <code>DescribeImageScanFindings</code> returns in paginated output. When you use this parameter, <code>DescribeImageScanFindings</code> returns only <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. To see the remaining results, send another <code>DescribeImageScanFindings</code> request with the returned <code>nextToken</code> value. You can specify a value between 1 and 100. If you don't use this parameter, <code>DescribeImageScanFindings</code> returns up to 100 results and a <code>nextToken</code> value, if applicable.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeImageScanFindingsRequest) -> dict:
    out: dict = {}
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    out["repositoryName"] = value["repository_name"]
    if "repository_type" in value:
        import capo_ecr_public.types.repository_type

        out["repositoryType"] = (
            capo_ecr_public.types.repository_type.serialize_aws_json_1_1(
                value["repository_type"]
            )
        )
    import capo_ecr_public.types.image_identifier

    out["imageId"] = capo_ecr_public.types.image_identifier.serialize_aws_json_1_1(
        value["image_id"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeImageScanFindingsRequest:
    out: DescribeImageScanFindingsRequest = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    else:
        out["repository_name"] = ""
    if data.get("repositoryType") is not None:
        import capo_ecr_public.types.repository_type

        out["repository_type"] = (
            capo_ecr_public.types.repository_type.deserialize_aws_json_1_1(
                data["repositoryType"]
            )
        )
    if data.get("imageId") is not None:
        import capo_ecr_public.types.image_identifier

        out["image_id"] = (
            capo_ecr_public.types.image_identifier.deserialize_aws_json_1_1(
                data["imageId"]
            )
        )
    else:
        raise DeserializationError("DescribeImageScanFindingsRequest.image_id required")
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
