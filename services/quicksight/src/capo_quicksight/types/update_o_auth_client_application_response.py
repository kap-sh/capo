"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateOAuthClientApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.o_auth_client_application_id
    import capo_quicksight.types.resource_status
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class UpdateOAuthClientApplicationResponse(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the OAuthClientApplication.</p>"""
    o_auth_client_application_id: NotRequired[
        "capo_quicksight.types.o_auth_client_application_id.OAuthClientApplicationId"
    ]
    """<p>The ID of the OAuthClientApplication. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.</p>"""
    update_status: NotRequired["capo_quicksight.types.resource_status.ResourceStatus"]
    """<p>The status of updating the OAuthClientApplication.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateOAuthClientApplicationResponse:
    out: UpdateOAuthClientApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("OAuthClientApplicationId") is not None:
        out["o_auth_client_application_id"] = data["OAuthClientApplicationId"]
    if data.get("UpdateStatus") is not None:
        import capo_quicksight.types.resource_status

        out["update_status"] = capo_quicksight.types.resource_status._deserialize_json(
            data["UpdateStatus"]
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
