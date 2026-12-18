"""Generated from Smithy shape ``com.amazonaws.appmonetization#PutCustomChargesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.custom_charge_list
    import capo_appmonetization.types.request_scope
    import capo_appmonetization.types.user_id


class PutCustomChargesRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    user_id: "capo_appmonetization.types.user_id.UserId"
    """The end user these charges bill."""
    charges: "capo_appmonetization.types.custom_charge_list.CustomChargeList"
    """The custom charges to add to this user's next invoice. Stored at the submitted grain; the service never splits a charge. Accepted all-or-nothing."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox."""


# --- restJson1 ser/de ---
def serialize_json(value: PutCustomChargesRequest) -> dict:
    out: dict = {}
    import capo_appmonetization.types.custom_charge_list

    out["charges"] = capo_appmonetization.types.custom_charge_list.serialize_json(
        value["charges"]
    )
    return out


def deserialize_json(data: dict) -> PutCustomChargesRequest:
    out: PutCustomChargesRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    else:
        out["user_id"] = ""
    if data.get("charges") is not None:
        import capo_appmonetization.types.custom_charge_list

        out["charges"] = capo_appmonetization.types.custom_charge_list.deserialize_json(
            data["charges"]
        )
    else:
        out["charges"] = []
    if data.get("scope") is not None:
        import capo_appmonetization.types.request_scope

        out["scope"] = capo_appmonetization.types.request_scope.deserialize_json(
            data["scope"]
        )
    else:
        import typing

        out["scope"] = typing.cast(
            "capo_appmonetization.types.request_scope.RequestScope", ""
        )
    return out
