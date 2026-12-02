"""Generated from Smithy shape ``com.amazonaws.ecrpublic#DescribePremiumRepositoriesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.max_results
    import capo_ecr_public.types.next_token
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_name_list


class DescribePremiumRepositoriesRequest(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID that's associated with the public registry that contains the premium repositories to describe. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>"""
    repository_names: NotRequired[
        "capo_ecr_public.types.repository_name_list.RepositoryNameList"
    ]
    """<p>The names of the premium repositories to describe. If this parameter isn't specified, all premium repositories in the registry are described. If you specify repository names, you can't use <code>maxResults</code> or <code>nextToken</code>.</p>"""
    max_results: NotRequired["capo_ecr_public.types.max_results.MaxResults"]
    """<p>The maximum number of results that <code>DescribePremiumRepositories</code> returns in paginated output. When you use this parameter, <code>DescribePremiumRepositories</code> returns only <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. To see the remaining results, send another <code>DescribePremiumRepositories</code> request with the returned <code>nextToken</code> value. You can specify a value between 1 and 1000. If you don't use this parameter, <code>DescribePremiumRepositories</code> returns up to 100 results and a <code>nextToken</code> value, if applicable.</p>"""
    next_token: NotRequired["capo_ecr_public.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> value that's returned from a previous paginated <code>DescribePremiumRepositories</code> request where you used <code>maxResults</code> and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the <code>nextToken</code> value. If there are no more results to return, this value is <code>null</code>.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribePremiumRepositoriesRequest) -> dict:
    out: dict = {}
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    if "repository_names" in value:
        import capo_ecr_public.types.repository_name_list

        out["repositoryNames"] = (
            capo_ecr_public.types.repository_name_list.serialize_aws_json_1_1(
                value["repository_names"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribePremiumRepositoriesRequest:
    out: DescribePremiumRepositoriesRequest = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryNames") is not None:
        import capo_ecr_public.types.repository_name_list

        out["repository_names"] = (
            capo_ecr_public.types.repository_name_list.deserialize_aws_json_1_1(
                data["repositoryNames"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
