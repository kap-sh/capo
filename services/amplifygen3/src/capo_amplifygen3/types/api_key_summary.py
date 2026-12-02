"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ApiKeySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.api_key_id
    import capo_amplifygen3.types.api_key_status


class ApiKeySummary(TypedDict, closed=True):
    api_key_id: "capo_amplifygen3.types.api_key_id.ApiKeyId"
    """<p>The ID of the API key.</p>"""
    status: "capo_amplifygen3.types.api_key_status.ApiKeyStatus"
    """<p>The status of the API key.</p>"""
    created_at: "datetime.datetime"
    """<p>The time at which the API key was created. The value is in ISO-8601 format.</p>"""
    updated_at: "datetime.datetime"
    """<p>The time at which the API key was last updated. The value is in ISO-8601 format. For a key that was never updated, this is the same as the creation time.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ApiKeySummary) -> dict:
    out: dict = {}
    out["ApiKeyId"] = value["api_key_id"]
    import capo_amplifygen3.types.api_key_status

    out["Status"] = capo_amplifygen3.types.api_key_status.serialize_json(
        value["status"]
    )
    import capo_amplifygen3.types._prelude.timestamp

    out["CreatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    import capo_amplifygen3.types._prelude.timestamp

    out["UpdatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
        value["updated_at"]
    )
    return out


def deserialize_json(data: dict) -> ApiKeySummary:
    out: ApiKeySummary = {}  # type: ignore[typeddict-item]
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
    if data.get("CreatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["created_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["updated_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
