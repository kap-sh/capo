"""Generated from Smithy shape ``com.amazonaws.inspector2#SendCisSessionTelemetryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.cis_session_messages
    import capo_inspector2.types.uuid


class SendCisSessionTelemetryRequest(TypedDict, closed=True):
    scan_job_id: "capo_inspector2.types.uuid.UUID"
    """<p>A unique identifier for the scan job.</p>"""
    session_token: "capo_inspector2.types.uuid.UUID"
    """<p>The unique token that identifies the CIS session.</p>"""
    messages: "capo_inspector2.types.cis_session_messages.CisSessionMessages"
    """<p>The CIS session telemetry messages.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SendCisSessionTelemetryRequest) -> dict:
    out: dict = {}
    out["scanJobId"] = value["scan_job_id"]
    out["sessionToken"] = value["session_token"]
    import capo_inspector2.types.cis_session_messages

    out["messages"] = capo_inspector2.types.cis_session_messages._serialize_json(
        value["messages"]
    )
    return out
