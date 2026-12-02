"""Generated from Smithy shape ``com.amazonaws.ecrpublic#DescribePremiumRepositoriesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.next_token
    import capo_ecr_public.types.premium_repository_list


class DescribePremiumRepositoriesResponse(TypedDict, closed=True):
    repositories: "capo_ecr_public.types.premium_repository_list.PremiumRepositoryList"
    """<p>A list of premium repository objects that describe the premium repositories.</p>"""
    next_token: NotRequired["capo_ecr_public.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> value to include in a future <code>DescribePremiumRepositories</code> request. When the results of a <code>DescribePremiumRepositories</code> request exceed <code>maxResults</code>, you can use this value to retrieve the next page of results. If there are no more results to return, this value is <code>null</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribePremiumRepositoriesResponse) -> dict:
    out: dict = {}
    import capo_ecr_public.types.premium_repository_list

    out["repositories"] = (
        capo_ecr_public.types.premium_repository_list.serialize_aws_json_1_1(
            value["repositories"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribePremiumRepositoriesResponse:
    out: DescribePremiumRepositoriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("repositories") is not None:
        import capo_ecr_public.types.premium_repository_list

        out["repositories"] = (
            capo_ecr_public.types.premium_repository_list.deserialize_aws_json_1_1(
                data["repositories"]
            )
        )
    else:
        out["repositories"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
