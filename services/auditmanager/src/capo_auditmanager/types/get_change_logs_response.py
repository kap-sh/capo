"""Generated from Smithy shape ``com.amazonaws.auditmanager#GetChangeLogsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.change_logs
    import capo_auditmanager.types.token


class GetChangeLogsResponse(TypedDict, closed=True):
    change_logs: NotRequired["capo_auditmanager.types.change_logs.ChangeLogs"]
    """<p>The list of user activity for the control. </p>"""
    next_token: NotRequired["capo_auditmanager.types.token.Token"]
    """<p>The pagination token that's used to fetch the next set of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetChangeLogsResponse:
    out: GetChangeLogsResponse = {}  # type: ignore[typeddict-item]
    if data.get("changeLogs") is not None:
        import capo_auditmanager.types.change_logs

        out["change_logs"] = capo_auditmanager.types.change_logs._deserialize_json(
            data["changeLogs"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
