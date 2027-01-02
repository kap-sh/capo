"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#GetServerDetailsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.associated_applications
    import capo_migrationhubstrategy.types.server_detail
    import capo_migrationhubstrategy.types.string


class GetServerDetailsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """<p> The token you use to retrieve the next set of results, or null if there are no more results. </p>"""
    server_detail: NotRequired[
        "capo_migrationhubstrategy.types.server_detail.ServerDetail"
    ]
    """<p> Detailed information about the server. </p>"""
    associated_applications: NotRequired[
        "capo_migrationhubstrategy.types.associated_applications.AssociatedApplications"
    ]
    """<p> The associated application group the server belongs to, as defined in AWS Application Discovery Service. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetServerDetailsResponse:
    out: GetServerDetailsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("serverDetail") is not None:
        import capo_migrationhubstrategy.types.server_detail

        out["server_detail"] = (
            capo_migrationhubstrategy.types.server_detail._deserialize_json(
                data["serverDetail"]
            )
        )
    if data.get("associatedApplications") is not None:
        import capo_migrationhubstrategy.types.associated_applications

        out["associated_applications"] = (
            capo_migrationhubstrategy.types.associated_applications._deserialize_json(
                data["associatedApplications"]
            )
        )
    return out
