"""Generated from Smithy shape ``com.amazonaws.connect#ListSecurityProfileApplicationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.applications
    import capo_connect.types.next_token
    import capo_connect.types.region_name
    import capo_connect.types.timestamp


class ListSecurityProfileApplicationsResponse(TypedDict, closed=True):
    applications: NotRequired["capo_connect.types.applications.Applications"]
    """<p>A list of the third-party application's metadata.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when this resource was last modified.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The Amazon Web Services Region where this resource was last modified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSecurityProfileApplicationsResponse:
    out: ListSecurityProfileApplicationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Applications") is not None:
        import capo_connect.types.applications

        out["applications"] = capo_connect.types.applications._deserialize_json(
            data["Applications"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp._deserialize_json(
            data["LastModifiedTime"]
        )
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    return out
