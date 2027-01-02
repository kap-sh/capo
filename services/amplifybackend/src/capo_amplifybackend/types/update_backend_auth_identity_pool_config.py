"""Generated from Smithy shape ``com.amazonaws.amplifybackend#UpdateBackendAuthIdentityPoolConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__boolean


class UpdateBackendAuthIdentityPoolConfig(TypedDict, closed=True):
    unauthenticated_login: NotRequired["capo_amplifybackend.types.__boolean.__boolean"]
    """<p>A boolean value that can be set to allow or disallow guest-level authorization into your Amplify app.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateBackendAuthIdentityPoolConfig) -> dict:
    out: dict = {}
    if "unauthenticated_login" in value:
        out["unauthenticatedLogin"] = value["unauthenticated_login"]
    return out
