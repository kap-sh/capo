"""Generated from Smithy shape ``com.amazonaws.apigateway#Deployment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.path_to_map_of_method_snapshot
    import capo_api_gateway.types.string
    import capo_api_gateway.types.timestamp


class Deployment(TypedDict, closed=True):
    id: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The identifier for the deployment resource.</p>"""
    description: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The description for the deployment resource.</p>"""
    created_date: NotRequired["capo_api_gateway.types.timestamp.Timestamp"]
    """<p>The date and time that the deployment resource was created.</p>"""
    api_summary: NotRequired[
        "capo_api_gateway.types.path_to_map_of_method_snapshot.PathToMapOfMethodSnapshot"
    ]
    """<p>A summary of the RestApi at the date and time that the deployment resource was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Deployment:
    out: Deployment = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("createdDate") is not None:
        import capo_api_gateway.types.timestamp

        out["created_date"] = capo_api_gateway.types.timestamp._deserialize_json(
            data["createdDate"]
        )
    if data.get("apiSummary") is not None:
        import capo_api_gateway.types.path_to_map_of_method_snapshot

        out["api_summary"] = (
            capo_api_gateway.types.path_to_map_of_method_snapshot._deserialize_json(
                data["apiSummary"]
            )
        )
    return out
