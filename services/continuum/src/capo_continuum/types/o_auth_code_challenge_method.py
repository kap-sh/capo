"""Generated from Smithy shape ``com.amazonaws.continuum#OAuthCodeChallengeMethod``."""

from typing import Literal, TypeAlias, cast

"""PKCE code challenge method."""
OAuthCodeChallengeMethod: TypeAlias = Literal["S256",]


# --- restJson1 ser/de ---
def serialize_json(value: OAuthCodeChallengeMethod) -> str:
    return value


def deserialize_json(data: str) -> OAuthCodeChallengeMethod:
    return cast(OAuthCodeChallengeMethod, data)
