"""Generated from Smithy shape ``com.amazonaws.ssm#GetAccessTokenRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.access_request_id


class GetAccessTokenRequest(TypedDict, closed=True):
    access_request_id: "capo_ssm.types.access_request_id.AccessRequestId"
    """<p>The ID of a just-in-time node access request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetAccessTokenRequest) -> dict:
    out: dict = {}
    out["AccessRequestId"] = value["access_request_id"]
    return out
