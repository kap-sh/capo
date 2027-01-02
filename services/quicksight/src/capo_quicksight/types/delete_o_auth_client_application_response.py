"""Generated from Smithy shape ``com.amazonaws.quicksight#DeleteOAuthClientApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.o_auth_client_application_id
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class DeleteOAuthClientApplicationResponse(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the OAuthClientApplication that you deleted.</p>"""
    o_auth_client_application_id: NotRequired[
        "capo_quicksight.types.o_auth_client_application_id.OAuthClientApplicationId"
    ]
    """<p>The ID of the OAuthClientApplication. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteOAuthClientApplicationResponse:
    out: DeleteOAuthClientApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("OAuthClientApplicationId") is not None:
        out["o_auth_client_application_id"] = data["OAuthClientApplicationId"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
