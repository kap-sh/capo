"""Generated from Smithy shape ``com.amazonaws.xray#GetServiceGraphResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.boolean
    import capo_xray.types.service_list
    import capo_xray.types.string
    import capo_xray.types.timestamp


class GetServiceGraphResult(TypedDict, closed=True):
    start_time: NotRequired["capo_xray.types.timestamp.Timestamp"]
    """<p>The start of the time frame for which the graph was generated.</p>"""
    end_time: NotRequired["capo_xray.types.timestamp.Timestamp"]
    """<p>The end of the time frame for which the graph was generated.</p>"""
    services: NotRequired["capo_xray.types.service_list.ServiceList"]
    """<p>The services that have processed a traced request during the specified time frame.</p>"""
    contains_old_group_versions: "capo_xray.types.boolean.Boolean"
    """<p>A flag indicating whether the group's filter expression has been consistent, or if the returned service graph may show traces from an older version of the group's filter expression.</p>"""
    next_token: NotRequired["capo_xray.types.string.String"]
    """<p>Pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetServiceGraphResult:
    out: GetServiceGraphResult = {}  # type: ignore[typeddict-item]
    if data.get("StartTime") is not None:
        import capo_xray.types.timestamp

        out["start_time"] = capo_xray.types.timestamp._deserialize_json(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_xray.types.timestamp

        out["end_time"] = capo_xray.types.timestamp._deserialize_json(data["EndTime"])
    if data.get("Services") is not None:
        import capo_xray.types.service_list

        out["services"] = capo_xray.types.service_list._deserialize_json(
            data["Services"]
        )
    if data.get("ContainsOldGroupVersions") is not None:
        out["contains_old_group_versions"] = data["ContainsOldGroupVersions"]
    else:
        out["contains_old_group_versions"] = False
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
