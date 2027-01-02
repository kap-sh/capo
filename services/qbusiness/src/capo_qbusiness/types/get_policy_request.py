"""Generated from Smithy shape ``com.amazonaws.qbusiness#GetPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id


class GetPolicyRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The unique identifier of the Amazon Q Business application.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetPolicyRequest) -> dict:
    out: dict = {}
    return out
