"""Generated from Smithy shape ``com.amazonaws.medialive#ListClusterAlertsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_cluster_alert
    import capo_medialive.types.__string


class ListClusterAlertsResponse(TypedDict, closed=True):
    alerts: NotRequired[
        "capo_medialive.types.__list_of_cluster_alert.__listOfClusterAlert"
    ]
    """The alerts found for this cluster"""
    next_token: NotRequired["capo_medialive.types.__string.__string"]
    """The token to use to retrieve the next page of results"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListClusterAlertsResponse:
    out: ListClusterAlertsResponse = {}  # type: ignore[typeddict-item]
    if data.get("alerts") is not None:
        import capo_medialive.types.__list_of_cluster_alert

        out["alerts"] = capo_medialive.types.__list_of_cluster_alert._deserialize_json(
            data["alerts"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
