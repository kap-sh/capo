"""Generated from Smithy shape ``com.amazonaws.continuum#OAuthCodeChallengeMethod``."""

from typing import Literal, TypeAlias, cast

"""<p>PKCE code challenge method.</p>"""
OAuthCodeChallengeMethod: TypeAlias = Literal["S256",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> OAuthCodeChallengeMethod:
    return cast(OAuthCodeChallengeMethod, data)
