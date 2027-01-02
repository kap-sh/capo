"""Generated from Smithy shape ``com.amazonaws.ssm#StartAccessRequestResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.access_request_id


class StartAccessRequestResponse(TypedDict, closed=True):
    access_request_id: NotRequired["capo_ssm.types.access_request_id.AccessRequestId"]
    """<p>The ID of the access request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartAccessRequestResponse:
    out: StartAccessRequestResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccessRequestId") is not None:
        out["access_request_id"] = data["AccessRequestId"]
    return out
