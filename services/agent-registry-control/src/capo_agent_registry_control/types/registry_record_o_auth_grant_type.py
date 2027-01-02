"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#RegistryRecordOAuthGrantType``."""

from typing import Literal, TypeAlias, cast

"""<p>The OAuth 2.0 grant type that a credential provider uses to obtain access tokens. <code>CLIENT_CREDENTIALS</code> obtains tokens for the client application itself and is the grant for sources such as MCP server and A2A agent card sources. <code>AUTHORIZATION_CODE</code> obtains tokens with a user's approval and is required for GitHub skill sources. A GitHub user approves access once. Later requests from the same IAM principal for the same registry, host, credential provider, scopes, and custom parameters reuse that approval.</p>"""
RegistryRecordOAuthGrantType: TypeAlias = Literal[
    "CLIENT_CREDENTIALS",
    "AUTHORIZATION_CODE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RegistryRecordOAuthGrantType) -> str:
    return value


def _deserialize_json(data: str) -> RegistryRecordOAuthGrantType:
    return cast(RegistryRecordOAuthGrantType, data)
