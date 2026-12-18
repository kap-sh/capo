"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetOneTimePriceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.one_time_price_id
    import capo_appmonetization.types.request_scope


class GetOneTimePriceRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app the one-time price belongs to."""
    one_time_price_id: "capo_appmonetization.types.one_time_price_id.OneTimePriceId"
    """The ID of the one-time price to return."""
    scope: "capo_appmonetization.types.request_scope.RequestScope"
    """Required. The environment: live or sandbox. live reads the published offering; sandbox reads the app's draft (what the sandbox runs)."""


# --- restJson1 ser/de ---
def serialize_json(value: GetOneTimePriceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetOneTimePriceRequest:
    out: GetOneTimePriceRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("oneTimePriceId") is not None:
        out["one_time_price_id"] = data["oneTimePriceId"]
    else:
        out["one_time_price_id"] = ""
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
