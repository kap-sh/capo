"""Generated from Smithy shape ``com.amazonaws.workdocs#DescribeNotificationSubscriptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workdocs.types.id_type
    import capo_workdocs.types.limit_type
    import capo_workdocs.types.page_marker_type


class DescribeNotificationSubscriptionsRequest(TypedDict, closed=True):
    organization_id: "capo_workdocs.types.id_type.IdType"
    """<p>The ID of the organization.</p>"""
    marker: NotRequired["capo_workdocs.types.page_marker_type.PageMarkerType"]
    """<p>The marker for the next set of results. (You received this marker from a previous call.)</p>"""
    limit: NotRequired["capo_workdocs.types.limit_type.LimitType"]
    """<p>The maximum number of items to return with this call.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeNotificationSubscriptionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeNotificationSubscriptionsRequest:
    out: DescribeNotificationSubscriptionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("OrganizationId") is not None:
        out["organization_id"] = data["OrganizationId"]
    else:
        out["organization_id"] = ""
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("Limit") is not None:
        out["limit"] = data["Limit"]
    return out
