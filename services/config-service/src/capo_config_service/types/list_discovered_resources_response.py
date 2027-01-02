"""Generated from Smithy shape ``com.amazonaws.configservice#ListDiscoveredResourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.next_token
    import capo_config_service.types.resource_identifier_list


class ListDiscoveredResourcesResponse(TypedDict, closed=True):
    resource_identifiers: NotRequired[
        "capo_config_service.types.resource_identifier_list.ResourceIdentifierList"
    ]
    """<p>The details that identify a resource that is discovered by Config, including the resource type, ID, and (if available) the custom resource name.</p>"""
    next_token: NotRequired["capo_config_service.types.next_token.NextToken"]
    """<p>The string that you use in a subsequent request to get the next page of results in a paginated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDiscoveredResourcesResponse:
    out: ListDiscoveredResourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("resourceIdentifiers") is not None:
        import capo_config_service.types.resource_identifier_list

        out["resource_identifiers"] = (
            capo_config_service.types.resource_identifier_list._deserialize_aws_json_1_1(
                data["resourceIdentifiers"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
