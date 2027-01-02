"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#ListConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.configurations
    import capo_application_discovery_service.types.next_token


class ListConfigurationsResponse(TypedDict, closed=True):
    configurations: NotRequired[
        "capo_application_discovery_service.types.configurations.Configurations"
    ]
    """<p>Returns configuration details, including the configuration ID, attribute names, and attribute values.</p>"""
    next_token: NotRequired[
        "capo_application_discovery_service.types.next_token.NextToken"
    ]
    """<p>Token to retrieve the next set of results. For example, if your call to ListConfigurations returned 100 items, but you set <code>ListConfigurationsRequest$maxResults</code> to 10, you received a set of 10 results along with this token. Use this token in the next query to retrieve the next set of 10.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListConfigurationsResponse:
    out: ListConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("configurations") is not None:
        import capo_application_discovery_service.types.configurations

        out["configurations"] = (
            capo_application_discovery_service.types.configurations._deserialize_aws_json_1_1(
                data["configurations"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
