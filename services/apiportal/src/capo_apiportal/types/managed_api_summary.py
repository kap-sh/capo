"""Generated from Smithy shape ``com.amazonaws.apiportal#ManagedApiSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_apiportal.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_apiportal.types.api_signature
    import capo_apiportal.types.managed_api_arn
    import capo_apiportal.types.managed_api_id


class ManagedApiSummary(TypedDict, closed=True):
    managed_api_id: "capo_apiportal.types.managed_api_id.ManagedApiId"
    """The identifier of the Managed API."""
    managed_api_arn: "capo_apiportal.types.managed_api_arn.ManagedApiArn"
    """The ARN of the Managed API."""
    api_signature: "capo_apiportal.types.api_signature.ApiSignature"
    """The attributes that identify the API."""
    created_at: "datetime.datetime"
    """When the resource was created."""
    updated_at: "datetime.datetime"
    """When the resource was last updated."""


# --- restJson1 ser/de ---
def serialize_json(value: ManagedApiSummary) -> dict:
    out: dict = {}
    out["managedApiId"] = value["managed_api_id"]
    out["managedApiArn"] = value["managed_api_arn"]
    import capo_apiportal.types.api_signature

    out["apiSignature"] = capo_apiportal.types.api_signature.serialize_json(
        value["api_signature"]
    )
    import capo_apiportal.types._prelude.timestamp

    out["createdAt"] = capo_apiportal.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    import capo_apiportal.types._prelude.timestamp

    out["updatedAt"] = capo_apiportal.types._prelude.timestamp.serialize_json(
        value["updated_at"]
    )
    return out


def deserialize_json(data: dict) -> ManagedApiSummary:
    out: ManagedApiSummary = {}  # type: ignore[typeddict-item]
    if data.get("managedApiId") is not None:
        out["managed_api_id"] = data["managedApiId"]
    else:
        out["managed_api_id"] = ""
    if data.get("managedApiArn") is not None:
        out["managed_api_arn"] = data["managedApiArn"]
    else:
        out["managed_api_arn"] = ""
    if data.get("apiSignature") is not None:
        import capo_apiportal.types.api_signature

        out["api_signature"] = capo_apiportal.types.api_signature.deserialize_json(
            data["apiSignature"]
        )
    else:
        raise DeserializationError("ManagedApiSummary.api_signature required")
    if data.get("createdAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["created_at"] = capo_apiportal.types._prelude.timestamp.deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["updated_at"] = capo_apiportal.types._prelude.timestamp.deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
