"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#CompleteResourceTokenAuthRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.completion_code
    import capo_bedrock_agentcore.types.request_uri
    import capo_bedrock_agentcore.types.user_identifier


class CompleteResourceTokenAuthRequest(TypedDict, closed=True):
    user_identifier: "capo_bedrock_agentcore.types.user_identifier.UserIdentifier"
    """<p>The OAuth2.0 token or user ID that was used to generate the workload access token used for initiating the user authorization flow to retrieve OAuth2.0 tokens.</p>"""
    session_uri: "capo_bedrock_agentcore.types.request_uri.RequestUri"
    """<p>Unique identifier for the user's authentication session for retrieving OAuth2 tokens. This ID tracks the authorization flow state across multiple requests and responses during the OAuth2 authentication process.</p>"""
    completion_code: NotRequired[
        "capo_bedrock_agentcore.types.completion_code.CompletionCode"
    ]
    """<p>The single-use code issued for this authorization session. AgentCore Identity appends this code to the authorization redirect as the <code>completion_code</code> query parameter. Read the value from the redirect that your application endpoint received, and pass that value through unchanged.</p> <p>Treat the completion code as a secret for your session, because any system that has the code can complete that session. Don't write the code to logs, metrics, or error messages. Don't store the code. Don't reuse a code for another session.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CompleteResourceTokenAuthRequest) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore.types.user_identifier

    out["userIdentifier"] = (
        capo_bedrock_agentcore.types.user_identifier._serialize_json(
            value["user_identifier"]
        )
    )
    out["sessionUri"] = value["session_uri"]
    if "completion_code" in value:
        out["completionCode"] = value["completion_code"]
    return out


def _redact_sensitive(value: CompleteResourceTokenAuthRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "user_identifier" in value:
        import capo_bedrock_agentcore.types.user_identifier

        out["user_identifier"] = (
            capo_bedrock_agentcore.types.user_identifier._redact_sensitive(
                value["user_identifier"]
            )
        )
    if "completion_code" in value:
        out["completion_code"] = "*** Sensitive Data Redacted ***"
    return out
