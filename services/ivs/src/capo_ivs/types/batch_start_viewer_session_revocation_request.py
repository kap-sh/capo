"""Generated from Smithy shape ``com.amazonaws.ivs#BatchStartViewerSessionRevocationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.batch_start_viewer_session_revocation_viewer_session_list


class BatchStartViewerSessionRevocationRequest(TypedDict, closed=True):
    viewer_sessions: "capo_ivs.types.batch_start_viewer_session_revocation_viewer_session_list.BatchStartViewerSessionRevocationViewerSessionList"
    """<p>Array of viewer sessions, one per channel-ARN and viewer-ID pair.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchStartViewerSessionRevocationRequest) -> dict:
    out: dict = {}
    import capo_ivs.types.batch_start_viewer_session_revocation_viewer_session_list

    out["viewerSessions"] = (
        capo_ivs.types.batch_start_viewer_session_revocation_viewer_session_list._serialize_json(
            value["viewer_sessions"]
        )
    )
    return out
