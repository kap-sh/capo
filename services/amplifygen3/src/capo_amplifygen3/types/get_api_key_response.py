"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetApiKeyResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.api_key
    import capo_amplifygen3.types.api_key_id
    import capo_amplifygen3.types.api_key_status


class GetApiKeyResponse(TypedDict, closed=True):
    api_key: "capo_amplifygen3.types.api_key.ApiKey"
    """<p>The value of the API key. The key value is a credential. Store it securely and don't log it.</p>"""
    api_key_id: "capo_amplifygen3.types.api_key_id.ApiKeyId"
    """<p>The ID of the API key. Use the ID to identify the key when you list or revoke keys.</p>"""
    created_at: "datetime.datetime"
    """<p>The time at which the API key was created. The value is in ISO-8601 format.</p>"""
    status: "capo_amplifygen3.types.api_key_status.ApiKeyStatus"
    """<p>The status of the API key.</p>"""
    updated_at: "datetime.datetime"
    """<p>The time at which the API key was last updated. The value is in ISO-8601 format. For a key that was never updated, this is the same as the creation time.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetApiKeyResponse) -> dict:
    out: dict = {}
    out["ApiKey"] = value["api_key"]
    out["ApiKeyId"] = value["api_key_id"]
    import capo_amplifygen3.types._prelude.timestamp

    out["CreatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    import capo_amplifygen3.types.api_key_status

    out["Status"] = capo_amplifygen3.types.api_key_status.serialize_json(
        value["status"]
    )
    import capo_amplifygen3.types._prelude.timestamp

    out["UpdatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
        value["updated_at"]
    )
    return out


def deserialize_json(data: dict) -> GetApiKeyResponse:
    out: GetApiKeyResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApiKey") is not None:
        out["api_key"] = data["ApiKey"]
    else:
        out["api_key"] = ""
    if data.get("ApiKeyId") is not None:
        out["api_key_id"] = data["ApiKeyId"]
    else:
        out["api_key_id"] = ""
    if data.get("CreatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["created_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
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
    if data.get("UpdatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["updated_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out


def redact_sensitive(value: GetApiKeyResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "api_key" in value:
        out["api_key"] = "*** Sensitive Data Redacted ***"
    return out
