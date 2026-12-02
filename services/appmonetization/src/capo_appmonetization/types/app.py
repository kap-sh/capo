"""Generated from Smithy shape ``com.amazonaws.appmonetization#App``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_description
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.app_name
    import capo_appmonetization.types.app_status
    import capo_appmonetization.types.resource_arn
    import capo_appmonetization.types.timestamp


class App(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The service-assigned identifier for the app."""
    name: "capo_appmonetization.types.app_name.AppName"
    """A human-readable display name for the app."""
    description: NotRequired[
        "capo_appmonetization.types.app_description.AppDescription"
    ]
    """A longer description of what the app does."""
    status: "capo_appmonetization.types.app_status.AppStatus"
    """The lifecycle status of the app."""
    created_at: NotRequired["capo_appmonetization.types.timestamp.Timestamp"]
    """The time the app was created."""
    arn: NotRequired["capo_appmonetization.types.resource_arn.ResourceArn"]
    """The resource ARN of this app."""


# --- restJson1 ser/de ---
def serialize_json(value: App) -> dict:
    out: dict = {}
    out["appId"] = value["app_id"]
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_appmonetization.types.app_status

    out["status"] = capo_appmonetization.types.app_status.serialize_json(
        value["status"]
    )
    if "created_at" in value:
        import capo_appmonetization.types.timestamp

        out["createdAt"] = capo_appmonetization.types.timestamp.serialize_json(
            value["created_at"]
        )
    if "arn" in value:
        out["arn"] = value["arn"]
    return out


def deserialize_json(data: dict) -> App:
    out: App = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("status") is not None:
        import capo_appmonetization.types.app_status

        out["status"] = capo_appmonetization.types.app_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_appmonetization.types.app_status.AppStatus", ""
        )
    if data.get("createdAt") is not None:
        import capo_appmonetization.types.timestamp

        out["created_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["createdAt"]
        )
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
