"""Generated from Smithy shape ``com.amazonaws.connect#ListSecurityProfileFlowModulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.allowed_flow_modules
    import capo_connect.types.next_token
    import capo_connect.types.region_name
    import capo_connect.types.timestamp


class ListSecurityProfileFlowModulesResponse(TypedDict, closed=True):
    allowed_flow_modules: NotRequired[
        "capo_connect.types.allowed_flow_modules.AllowedFlowModules"
    ]
    """<p> A list of Flow Modules an AI Agent can invoke as a tool. </p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p> The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. </p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p> The time the flow module was last modified. </p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p> The Region that flow module was last modified in. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSecurityProfileFlowModulesResponse:
    out: ListSecurityProfileFlowModulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("AllowedFlowModules") is not None:
        import capo_connect.types.allowed_flow_modules

        out["allowed_flow_modules"] = (
            capo_connect.types.allowed_flow_modules._deserialize_json(
                data["AllowedFlowModules"]
            )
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
