"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#AdminListUserSessionsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.pagination_key
    import capo_cognito_identity_provider.types.sessions_list_type


class AdminListUserSessionsResponse(TypedDict, closed=True):
    sessions: NotRequired[
        "capo_cognito_identity_provider.types.sessions_list_type.SessionsListType"
    ]
    """<p>A list of the user's active sessions. Each element describes one token session or SSO session.</p>"""
    next_token: NotRequired[
        "capo_cognito_identity_provider.types.pagination_key.PaginationKey"
    ]
    """<p>The pagination token to use in a subsequent request to retrieve the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AdminListUserSessionsResponse:
    out: AdminListUserSessionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Sessions") is not None:
        import capo_cognito_identity_provider.types.sessions_list_type

        out["sessions"] = (
            capo_cognito_identity_provider.types.sessions_list_type._deserialize_aws_json_1_1(
                data["Sessions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: AdminListUserSessionsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sessions" in value:
        import capo_cognito_identity_provider.types.sessions_list_type

        out["sessions"] = (
            capo_cognito_identity_provider.types.sessions_list_type._redact_sensitive(
                value["sessions"]
            )
        )
    return out
