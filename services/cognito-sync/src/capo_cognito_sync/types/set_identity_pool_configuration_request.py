"""Generated from Smithy shape ``com.amazonaws.cognitosync#SetIdentityPoolConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_sync.types.cognito_streams
    import capo_cognito_sync.types.identity_pool_id
    import capo_cognito_sync.types.push_sync


class SetIdentityPoolConfigurationRequest(TypedDict, closed=True):
    identity_pool_id: "capo_cognito_sync.types.identity_pool_id.IdentityPoolId"
    """<p>A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. This is the ID of the pool to modify.</p>"""
    push_sync: NotRequired["capo_cognito_sync.types.push_sync.PushSync"]
    """<p>Options to apply to this identity pool for push synchronization.</p>"""
    cognito_streams: NotRequired[
        "capo_cognito_sync.types.cognito_streams.CognitoStreams"
    ]
    """Options to apply to this identity pool for Amazon Cognito streams."""


# --- restJson1 ser/de ---
def _serialize_json(value: SetIdentityPoolConfigurationRequest) -> dict:
    out: dict = {}
    if "push_sync" in value:
        import capo_cognito_sync.types.push_sync

        out["PushSync"] = capo_cognito_sync.types.push_sync._serialize_json(
            value["push_sync"]
        )
    if "cognito_streams" in value:
        import capo_cognito_sync.types.cognito_streams

        out["CognitoStreams"] = capo_cognito_sync.types.cognito_streams._serialize_json(
            value["cognito_streams"]
        )
    return out
