"""Generated from Smithy shape ``com.amazonaws.apiportal#CreateManagedApiResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_apiportal.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_apiportal.types.api_signature
    import capo_apiportal.types.managed_api_arn
    import capo_apiportal.types.managed_api_id
    import capo_apiportal.types.tags


class CreateManagedApiResponse(TypedDict, closed=True):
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
    tags: NotRequired["capo_apiportal.types.tags.Tags"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateManagedApiResponse:
    out: CreateManagedApiResponse = {}  # type: ignore[typeddict-item]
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

        out["api_signature"] = capo_apiportal.types.api_signature._deserialize_json(
            data["apiSignature"]
        )
    else:
        raise DeserializationError("CreateManagedApiResponse.api_signature required")
    if data.get("createdAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["created_at"] = capo_apiportal.types._prelude.timestamp._deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["updated_at"] = capo_apiportal.types._prelude.timestamp._deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("tags") is not None:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags._deserialize_json(data["tags"])
    return out
