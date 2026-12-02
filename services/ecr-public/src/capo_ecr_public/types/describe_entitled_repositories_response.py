"""Generated from Smithy shape ``com.amazonaws.ecrpublic#DescribeEntitledRepositoriesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.entitled_repository_list
    import capo_ecr_public.types.next_token


class DescribeEntitledRepositoriesResponse(TypedDict, closed=True):
    repositories: (
        "capo_ecr_public.types.entitled_repository_list.EntitledRepositoryList"
    )
    """<p>A list of premium repositories that you're entitled to. Each entry is a repository and product pair. A repository that you can access through more than one product appears once for each product, and the same pair can appear on more than one page. Group entries by <code>repositoryArn</code>.</p>"""
    next_token: NotRequired["capo_ecr_public.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> value to include in a future <code>DescribeEntitledRepositories</code> request. When the results of a <code>DescribeEntitledRepositories</code> request exceed <code>maxResults</code>, you can use this value to retrieve the next page of results. If there are no more results to return, this value is <code>null</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeEntitledRepositoriesResponse) -> dict:
    out: dict = {}
    import capo_ecr_public.types.entitled_repository_list

    out["repositories"] = (
        capo_ecr_public.types.entitled_repository_list.serialize_aws_json_1_1(
            value["repositories"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeEntitledRepositoriesResponse:
    out: DescribeEntitledRepositoriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("repositories") is not None:
        import capo_ecr_public.types.entitled_repository_list

        out["repositories"] = (
            capo_ecr_public.types.entitled_repository_list.deserialize_aws_json_1_1(
                data["repositories"]
            )
        )
    else:
        out["repositories"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
