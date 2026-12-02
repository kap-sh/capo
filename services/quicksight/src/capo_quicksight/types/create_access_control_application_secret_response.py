"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateAccessControlApplicationSecretResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.status_code2


class CreateAccessControlApplicationSecretResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code2.StatusCode2"
    """<p>The HTTP status of the request.</p>"""
    request_id: "str"
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    client_secret_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the client secret.</p>"""
    created_at: "datetime.datetime"
    """<p>The time when the client secret was created.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateAccessControlApplicationSecretResponse) -> dict:
    out: dict = {}
    out["RequestId"] = value["request_id"]
    out["ClientSecretId"] = value["client_secret_id"]
    import capo_quicksight.types._prelude.timestamp

    out["CreatedAt"] = capo_quicksight.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    return out


def deserialize_json(data: dict) -> CreateAccessControlApplicationSecretResponse:
    out: CreateAccessControlApplicationSecretResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    else:
        out["request_id"] = ""
    if data.get("ClientSecretId") is not None:
        out["client_secret_id"] = data["ClientSecretId"]
    else:
        out["client_secret_id"] = ""
    if data.get("CreatedAt") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["created_at"] = capo_quicksight.types._prelude.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
