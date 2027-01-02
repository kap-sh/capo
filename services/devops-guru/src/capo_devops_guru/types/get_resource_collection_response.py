"""Generated from Smithy shape ``com.amazonaws.devopsguru#GetResourceCollectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.resource_collection_filter
    import capo_devops_guru.types.uuid_next_token


class GetResourceCollectionResponse(TypedDict, closed=True):
    resource_collection: NotRequired[
        "capo_devops_guru.types.resource_collection_filter.ResourceCollectionFilter"
    ]
    """<p> The requested list of Amazon Web Services resource collections. The two types of Amazon Web Services resource collections supported are Amazon Web Services CloudFormation stacks and Amazon Web Services resources that contain the same Amazon Web Services tag. DevOps Guru can be configured to analyze the Amazon Web Services resources that are defined in the stacks or that are tagged using the same tag <i>key</i>. You can specify up to 500 Amazon Web Services CloudFormation stacks. </p>"""
    next_token: NotRequired["capo_devops_guru.types.uuid_next_token.UuidNextToken"]
    """<p>The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetResourceCollectionResponse:
    out: GetResourceCollectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceCollection") is not None:
        import capo_devops_guru.types.resource_collection_filter

        out["resource_collection"] = (
            capo_devops_guru.types.resource_collection_filter._deserialize_json(
                data["ResourceCollection"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
