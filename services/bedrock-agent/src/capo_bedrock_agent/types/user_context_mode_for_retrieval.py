"""Generated from Smithy shape ``com.amazonaws.bedrockagent#UserContextModeForRetrieval``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies the end-user identity that a knowledge base uses to filter retrieval results by document access controls. Valid values:</p> <ul> <li> <p> <code>API_INPUT_ONLY</code> – The knowledge base uses only the user context in the request. This is the default.</p> </li> <li> <p> <code>IDENTITY_ENHANCED_SESSION_ELSE_API_INPUT</code> – The knowledge base uses the user identity from a trusted identity-enhanced session. If you also include a user context in the request, it must match the session identity. Otherwise, the request fails with a validation error. If you don't make the request with an identity-enhanced session, the knowledge base uses the user context in the request.</p> </li> <li> <p> <code>IDENTITY_ENHANCED_SESSION</code> – The knowledge base uses only the user identity from a trusted identity-enhanced session and ignores any user context in the request.</p> </li> </ul>"""
UserContextModeForRetrieval: TypeAlias = Literal[
    "API_INPUT_ONLY",
    "IDENTITY_ENHANCED_SESSION_ELSE_API_INPUT",
    "IDENTITY_ENHANCED_SESSION",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UserContextModeForRetrieval) -> str:
    return value


def _deserialize_json(data: str) -> UserContextModeForRetrieval:
    return cast(UserContextModeForRetrieval, data)
