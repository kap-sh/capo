"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListDomainsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.domain_list
    import capo_sagemaker.types.next_token


class ListDomainsResponse(TypedDict, closed=True):
    domains: NotRequired["capo_sagemaker.types.domain_list.DomainList"]
    """<p>The list of domains.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous response was truncated, you will receive this token. Use it in your next request to receive the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDomainsResponse:
    out: ListDomainsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Domains") is not None:
        import capo_sagemaker.types.domain_list

        out["domains"] = capo_sagemaker.types.domain_list._deserialize_aws_json_1_1(
            data["Domains"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
