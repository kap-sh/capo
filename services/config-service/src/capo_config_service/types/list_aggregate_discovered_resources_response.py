"""Generated from Smithy shape ``com.amazonaws.configservice#ListAggregateDiscoveredResourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.discovered_resource_identifier_list
    import capo_config_service.types.next_token


class ListAggregateDiscoveredResourcesResponse(TypedDict, closed=True):
    resource_identifiers: NotRequired[
        "capo_config_service.types.discovered_resource_identifier_list.DiscoveredResourceIdentifierList"
    ]
    """<p>Returns a list of <code>ResourceIdentifiers</code> objects.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> string returned on a previous page that you use to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAggregateDiscoveredResourcesResponse:
    out: ListAggregateDiscoveredResourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceIdentifiers") is not None:
        import capo_config_service.types.discovered_resource_identifier_list

        out["resource_identifiers"] = (
            capo_config_service.types.discovered_resource_identifier_list._deserialize_aws_json_1_1(
                data["ResourceIdentifiers"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
