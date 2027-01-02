"""Generated from Smithy shape ``com.amazonaws.securityagent#GetApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.application_id


class GetApplicationRequest(TypedDict, closed=True):
    application_id: "capo_securityagent.types.application_id.ApplicationId"
    """<p>The unique identifier of the application to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetApplicationRequest) -> dict:
    out: dict = {}
    out["applicationId"] = value["application_id"]
    return out
