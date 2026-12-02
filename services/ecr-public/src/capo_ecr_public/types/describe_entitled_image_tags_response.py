"""Generated from Smithy shape ``com.amazonaws.ecrpublic#DescribeEntitledImageTagsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.entitled_image_tag_detail_list
    import capo_ecr_public.types.next_token
    import capo_ecr_public.types.registry_alias_name
    import capo_ecr_public.types.repository_name


class DescribeEntitledImageTagsResponse(TypedDict, closed=True):
    repository_name: NotRequired["capo_ecr_public.types.repository_name.RepositoryName"]
    """<p>The name of the premium repository that's associated with the request.</p>"""
    registry_alias: NotRequired[
        "capo_ecr_public.types.registry_alias_name.RegistryAliasName"
    ]
    """<p>The registry alias that's associated with the request.</p>"""
    image_tag_details: "capo_ecr_public.types.entitled_image_tag_detail_list.EntitledImageTagDetailList"
    """<p>The image tag details for the images in the premium repository.</p>"""
    next_token: NotRequired["capo_ecr_public.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> value to include in a future <code>DescribeEntitledImageTags</code> request. When the results of a <code>DescribeEntitledImageTags</code> request exceed <code>maxResults</code>, you can use this value to retrieve the next page of results. If there are no more results to return, this value is <code>null</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeEntitledImageTagsResponse) -> dict:
    out: dict = {}
    if "repository_name" in value:
        out["repositoryName"] = value["repository_name"]
    if "registry_alias" in value:
        out["registryAlias"] = value["registry_alias"]
    import capo_ecr_public.types.entitled_image_tag_detail_list

    out["imageTagDetails"] = (
        capo_ecr_public.types.entitled_image_tag_detail_list.serialize_aws_json_1_1(
            value["image_tag_details"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeEntitledImageTagsResponse:
    out: DescribeEntitledImageTagsResponse = {}  # type: ignore[typeddict-item]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("registryAlias") is not None:
        out["registry_alias"] = data["registryAlias"]
    if data.get("imageTagDetails") is not None:
        import capo_ecr_public.types.entitled_image_tag_detail_list

        out["image_tag_details"] = (
            capo_ecr_public.types.entitled_image_tag_detail_list.deserialize_aws_json_1_1(
                data["imageTagDetails"]
            )
        )
    else:
        out["image_tag_details"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
