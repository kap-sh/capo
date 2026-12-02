"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RevokeApiKeyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.api_key_id
    import capo_amplifygen3.types.api_key_status


class RevokeApiKeyResponse(TypedDict, closed=True):
    api_key_id: "capo_amplifygen3.types.api_key_id.ApiKeyId"
    """<p>The ID of the API key that was revoked.</p>"""
    status: "capo_amplifygen3.types.api_key_status.ApiKeyStatus"
    """<p>The status of the API key after the request. The status is always INACTIVE.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RevokeApiKeyResponse) -> dict:
    out: dict = {}
    out["ApiKeyId"] = value["api_key_id"]
    import capo_amplifygen3.types.api_key_status

    out["Status"] = capo_amplifygen3.types.api_key_status.serialize_json(
        value["status"]
    )
    return out


def deserialize_json(data: dict) -> RevokeApiKeyResponse:
    out: RevokeApiKeyResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApiKeyId") is not None:
        out["api_key_id"] = data["ApiKeyId"]
    else:
        out["api_key_id"] = ""
    if data.get("Status") is not None:
        import capo_amplifygen3.types.api_key_status

        out["status"] = capo_amplifygen3.types.api_key_status.deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.api_key_status.ApiKeyStatus", ""
        )
    return out
