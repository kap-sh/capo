"""Generated from Smithy shape ``com.amazonaws.appflow#DescribeConnectorProfilesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.connector_profile_detail_list
    import capo_appflow.types.next_token


class DescribeConnectorProfilesResponse(TypedDict, closed=True):
    connector_profile_details: NotRequired[
        "capo_appflow.types.connector_profile_detail_list.ConnectorProfileDetailList"
    ]
    """<p> Returns information about the connector profiles associated with the flow. </p>"""
    next_token: NotRequired["capo_appflow.types.next_token.NextToken"]
    """<p> The pagination token for the next page of data. If <code>nextToken=null</code>, this means that all records have been fetched. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeConnectorProfilesResponse:
    out: DescribeConnectorProfilesResponse = {}  # type: ignore[typeddict-item]
    if data.get("connectorProfileDetails") is not None:
        import capo_appflow.types.connector_profile_detail_list

        out["connector_profile_details"] = (
            capo_appflow.types.connector_profile_detail_list._deserialize_json(
                data["connectorProfileDetails"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
