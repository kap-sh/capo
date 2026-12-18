"""Generated from Smithy shape ``com.amazonaws.qbusiness#GetGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.data_source_id
    import capo_qbusiness.types.group_name
    import capo_qbusiness.types.index_id


class GetGroupRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The identifier of the application id the group is attached to.</p>"""
    index_id: "capo_qbusiness.types.index_id.IndexId"
    """<p>The identifier of the index the group is attached to.</p>"""
    group_name: "capo_qbusiness.types.group_name.GroupName"
    """<p>The name of the group.</p>"""
    data_source_id: NotRequired["capo_qbusiness.types.data_source_id.DataSourceId"]
    """<p>The identifier of the data source the group is attached to.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetGroupRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetGroupRequest:
    out: GetGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("indexId") is not None:
        out["index_id"] = data["indexId"]
    else:
        out["index_id"] = ""
    if data.get("groupName") is not None:
        out["group_name"] = data["groupName"]
    else:
        out["group_name"] = ""
    if data.get("dataSourceId") is not None:
        out["data_source_id"] = data["dataSourceId"]
    return out
