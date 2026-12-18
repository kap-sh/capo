"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ListAvailableModuleVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.module_id
    import capo_rtbfabric.types.module_version_status


class ListAvailableModuleVersionsRequest(TypedDict, closed=True):
    module_id: "capo_rtbfabric.types.module_id.ModuleId"
    """<p>The module's ID.</p>"""
    status: NotRequired[
        "capo_rtbfabric.types.module_version_status.ModuleVersionStatus"
    ]
    """<p>Lists only versions in this status. Only ACTIVE and DEPRECATED versions are listed, so another value returns an empty list.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results for each page, from 1 to 10. The default is 10.</p>"""
    next_token: NotRequired["str"]
    """<p>If nextToken is returned, there are more results available. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours; using an expired token fails with ValidationException.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAvailableModuleVersionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAvailableModuleVersionsRequest:
    out: ListAvailableModuleVersionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("moduleId") is not None:
        out["module_id"] = data["moduleId"]
    else:
        out["module_id"] = ""
    if data.get("status") is not None:
        import capo_rtbfabric.types.module_version_status

        out["status"] = capo_rtbfabric.types.module_version_status.deserialize_json(
            data["status"]
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
