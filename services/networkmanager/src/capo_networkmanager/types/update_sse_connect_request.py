"""Generated from Smithy shape ``com.amazonaws.networkmanager#UpdateSseConnectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.boolean
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.sse_connect_id
    import capo_networkmanager.types.sse_region_name_list


class UpdateSseConnectRequest(TypedDict, closed=True):
    sse_connect_id: "capo_networkmanager.types.sse_connect_id.SseConnectId"
    """<p>The ID of the SSE connect to update.</p>"""
    sse_regions: NotRequired[
        "capo_networkmanager.types.sse_region_name_list.SseRegionNameList"
    ]
    """<p>The complete list of Regions where the SSE connect peers with the SSE provider. This list replaces the current Regions. You must specify at least two Regions, and the SSE provider must be available in each Region. If you omit this parameter, the Regions are unchanged.</p>"""
    description: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The new description of the SSE connect. If you omit this parameter, the description is unchanged.</p>"""
    dry_run: NotRequired["capo_networkmanager.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>AccessDeniedException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateSseConnectRequest) -> dict:
    out: dict = {}
    if "sse_regions" in value:
        import capo_networkmanager.types.sse_region_name_list

        out["SseRegions"] = (
            capo_networkmanager.types.sse_region_name_list.serialize_json(
                value["sse_regions"]
            )
        )
    if "description" in value:
        out["Description"] = value["description"]
    if "dry_run" in value:
        out["DryRun"] = value["dry_run"]
    return out


def deserialize_json(data: dict) -> UpdateSseConnectRequest:
    out: UpdateSseConnectRequest = {}  # type: ignore[typeddict-item]
    if data.get("SseConnectId") is not None:
        out["sse_connect_id"] = data["SseConnectId"]
    else:
        out["sse_connect_id"] = ""
    if data.get("SseRegions") is not None:
        import capo_networkmanager.types.sse_region_name_list

        out["sse_regions"] = (
            capo_networkmanager.types.sse_region_name_list.deserialize_json(
                data["SseRegions"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DryRun") is not None:
        out["dry_run"] = data["DryRun"]
    return out
