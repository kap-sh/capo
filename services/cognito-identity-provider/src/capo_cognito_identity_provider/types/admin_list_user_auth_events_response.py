"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#AdminListUserAuthEventsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.auth_events_type
    import capo_cognito_identity_provider.types.pagination_key


class AdminListUserAuthEventsResponse(TypedDict, closed=True):
    auth_events: NotRequired[
        "capo_cognito_identity_provider.types.auth_events_type.AuthEventsType"
    ]
    """<p>The response object. It includes the <code>EventID</code>, <code>EventType</code>, <code>CreationDate</code>, <code>EventRisk</code>, and <code>EventResponse</code>.</p>"""
    next_token: NotRequired[
        "capo_cognito_identity_provider.types.pagination_key.PaginationKey"
    ]
    """<p>The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AdminListUserAuthEventsResponse:
    out: AdminListUserAuthEventsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AuthEvents") is not None:
        import capo_cognito_identity_provider.types.auth_events_type

        out["auth_events"] = (
            capo_cognito_identity_provider.types.auth_events_type._deserialize_aws_json_1_1(
                data["AuthEvents"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
