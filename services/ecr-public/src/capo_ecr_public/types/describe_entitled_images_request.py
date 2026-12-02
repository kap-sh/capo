"""Generated from Smithy shape ``com.amazonaws.ecrpublic#DescribeEntitledImagesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.image_identifier_list
    import capo_ecr_public.types.max_results
    import capo_ecr_public.types.next_token
    import capo_ecr_public.types.registry_alias_name
    import capo_ecr_public.types.repository_name


class DescribeEntitledImagesRequest(TypedDict, closed=True):
    repository_name: "capo_ecr_public.types.repository_name.RepositoryName"
    """<p>The name of the premium repository that contains the images to describe.</p>"""
    registry_alias: "capo_ecr_public.types.registry_alias_name.RegistryAliasName"
    """<p>The registry alias of the publisher that owns the premium repository. The alias is the first part of the premium repository URI.</p>"""
    image_ids: NotRequired[
        "capo_ecr_public.types.image_identifier_list.ImageIdentifierList"
    ]
    """<p>The list of image IDs for the requested premium repository. If you specify images with <code>imageIds</code>, you can't use <code>maxResults</code> or <code>nextToken</code>.</p>"""
    next_token: NotRequired["capo_ecr_public.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> value that's returned from a previous paginated <code>DescribeEntitledImages</code> request where you used <code>maxResults</code> and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. If there are no more results to return, this value is <code>null</code>.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>"""
    max_results: NotRequired["capo_ecr_public.types.max_results.MaxResults"]
    """<p>The maximum number of results that <code>DescribeEntitledImages</code> returns in paginated output. When you use this parameter, <code>DescribeEntitledImages</code> returns only <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. To see the remaining results, send another <code>DescribeEntitledImages</code> request with the returned <code>nextToken</code> value. You can specify a value between 1 and 1000. If you don't use this parameter, <code>DescribeEntitledImages</code> returns up to 100 results and a <code>nextToken</code> value, if applicable.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeEntitledImagesRequest) -> dict:
    out: dict = {}
    out["repositoryName"] = value["repository_name"]
    out["registryAlias"] = value["registry_alias"]
    if "image_ids" in value:
        import capo_ecr_public.types.image_identifier_list

        out["imageIds"] = (
            capo_ecr_public.types.image_identifier_list.serialize_aws_json_1_1(
                value["image_ids"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeEntitledImagesRequest:
    out: DescribeEntitledImagesRequest = {}  # type: ignore[typeddict-item]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    else:
        out["repository_name"] = ""
    if data.get("registryAlias") is not None:
        out["registry_alias"] = data["registryAlias"]
    else:
        out["registry_alias"] = ""
    if data.get("imageIds") is not None:
        import capo_ecr_public.types.image_identifier_list

        out["image_ids"] = (
            capo_ecr_public.types.image_identifier_list.deserialize_aws_json_1_1(
                data["imageIds"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
