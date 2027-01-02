"""Generated from Smithy shape ``com.amazonaws.amplifybackend#BackendAuthSocialProviderConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string


class BackendAuthSocialProviderConfig(TypedDict, closed=True):
    client_id: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>Describes the client_id, which can be obtained from the third-party social federation provider.</p>"""
    client_secret: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>Describes the client_secret, which can be obtained from third-party social federation providers.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BackendAuthSocialProviderConfig) -> dict:
    out: dict = {}
    if "client_id" in value:
        out["client_id"] = value["client_id"]
    if "client_secret" in value:
        out["client_secret"] = value["client_secret"]
    return out


def _deserialize_json(data: dict) -> BackendAuthSocialProviderConfig:
    out: BackendAuthSocialProviderConfig = {}  # type: ignore[typeddict-item]
    if data.get("client_id") is not None:
        out["client_id"] = data["client_id"]
    if data.get("client_secret") is not None:
        out["client_secret"] = data["client_secret"]
    return out
