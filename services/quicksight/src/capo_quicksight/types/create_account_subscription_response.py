"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateAccountSubscriptionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.signup_response
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class CreateAccountSubscriptionResponse(TypedDict, closed=True):
    signup_response: NotRequired["capo_quicksight.types.signup_response.SignupResponse"]
    """<p>A <code>SignupResponse</code> object that returns information about a newly created Quick Sight account.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAccountSubscriptionResponse:
    out: CreateAccountSubscriptionResponse = {}  # type: ignore[typeddict-item]
    if data.get("SignupResponse") is not None:
        import capo_quicksight.types.signup_response

        out["signup_response"] = (
            capo_quicksight.types.signup_response._deserialize_json(
                data["SignupResponse"]
            )
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
