"""Generated from Smithy shape ``com.amazonaws.quicksight#DeleteAccessControlApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.status_code2


class DeleteAccessControlApplicationResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code2.StatusCode2"
    """<p>The HTTP status of the request.</p>"""
    request_id: "str"
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    application_id: NotRequired["str"]
    """<p>The ID of the deleted access control application.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteAccessControlApplicationResponse) -> dict:
    out: dict = {}
    out["RequestId"] = value["request_id"]
    if "application_id" in value:
        out["ApplicationId"] = value["application_id"]
    return out


def deserialize_json(data: dict) -> DeleteAccessControlApplicationResponse:
    out: DeleteAccessControlApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    else:
        out["request_id"] = ""
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    return out
