"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateDashboardLinksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.link_entity_arn_list
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class UpdateDashboardLinksResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    dashboard_arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the dashboard.</p>"""
    link_entities: NotRequired[
        "capo_quicksight.types.link_entity_arn_list.LinkEntityArnList"
    ]
    """<p>A list of analysis Amazon Resource Names (ARNs) to be linked to the dashboard.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDashboardLinksResponse:
    out: UpdateDashboardLinksResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("DashboardArn") is not None:
        out["dashboard_arn"] = data["DashboardArn"]
    if data.get("LinkEntities") is not None:
        import capo_quicksight.types.link_entity_arn_list

        out["link_entities"] = (
            capo_quicksight.types.link_entity_arn_list._deserialize_json(
                data["LinkEntities"]
            )
        )
    return out
