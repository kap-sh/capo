"""Generated from Smithy shape ``com.amazonaws.ecrpublic#DescribeRepositoriesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.next_token
    import capo_ecr_public.types.repository_list


class DescribeRepositoriesResponse(TypedDict, closed=True):
    repositories: NotRequired["capo_ecr_public.types.repository_list.RepositoryList"]
    """<p>A list of repository objects corresponding to valid repositories.</p>"""
    next_token: NotRequired["capo_ecr_public.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> value to include in a future <code>DescribeRepositories</code> request. When the results of a <code>DescribeRepositories</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. If there are no more results to return, this value is <code>null</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeRepositoriesResponse:
    out: DescribeRepositoriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("repositories") is not None:
        import capo_ecr_public.types.repository_list

        out["repositories"] = (
            capo_ecr_public.types.repository_list._deserialize_aws_json_1_1(
                data["repositories"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
