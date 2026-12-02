"""Generated from Smithy shape ``com.amazonaws.appmonetization#DeleteAppResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.app_status
    import capo_appmonetization.types.resource_arn


class DeleteAppResponse(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the deleted app."""
    status: "capo_appmonetization.types.app_status.AppStatus"
    """The resource status after deletion."""
    arn: NotRequired["capo_appmonetization.types.resource_arn.ResourceArn"]
    """The resource ARN of the deleted app."""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteAppResponse) -> dict:
    out: dict = {}
    out["appId"] = value["app_id"]
    import capo_appmonetization.types.app_status

    out["status"] = capo_appmonetization.types.app_status.serialize_json(
        value["status"]
    )
    if "arn" in value:
        out["arn"] = value["arn"]
    return out


def deserialize_json(data: dict) -> DeleteAppResponse:
    out: DeleteAppResponse = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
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
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
