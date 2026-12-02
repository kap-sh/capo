"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ListAvailableModuleVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.available_module_version_summary_list
    import capo_rtbfabric.types.module_id


class ListAvailableModuleVersionsResponse(TypedDict, closed=True):
    module_id: "capo_rtbfabric.types.module_id.ModuleId"
    """<p>The module's ID.</p>"""
    versions: "capo_rtbfabric.types.available_module_version_summary_list.AvailableModuleVersionSummaryList"
    """<p>The versions on this page, highest version first.</p>"""
    next_token: NotRequired["str"]
    """<p>If nextToken is returned, there are more results available. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours; using an expired token fails with ValidationException.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAvailableModuleVersionsResponse) -> dict:
    out: dict = {}
    out["moduleId"] = value["module_id"]
    import capo_rtbfabric.types.available_module_version_summary_list

    out["versions"] = (
        capo_rtbfabric.types.available_module_version_summary_list.serialize_json(
            value["versions"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListAvailableModuleVersionsResponse:
    out: ListAvailableModuleVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("moduleId") is not None:
        out["module_id"] = data["moduleId"]
    else:
        out["module_id"] = ""
    if data.get("versions") is not None:
        import capo_rtbfabric.types.available_module_version_summary_list

        out["versions"] = (
            capo_rtbfabric.types.available_module_version_summary_list.deserialize_json(
                data["versions"]
            )
        )
    else:
        out["versions"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
