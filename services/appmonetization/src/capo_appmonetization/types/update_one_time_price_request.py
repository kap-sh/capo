"""Generated from Smithy shape ``com.amazonaws.appmonetization#UpdateOneTimePriceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.client_token
    import capo_appmonetization.types.one_time_price_definition
    import capo_appmonetization.types.one_time_price_id


class UpdateOneTimePriceRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app the one-time price belongs to."""
    one_time_price_id: "capo_appmonetization.types.one_time_price_id.OneTimePriceId"
    """The ID of the one-time price to update."""
    definition: (
        "capo_appmonetization.types.one_time_price_definition.OneTimePriceDefinition"
    )
    """The new definition to apply to the one-time price, including its display name, price, metric, and credited capacity."""
    client_token: NotRequired["capo_appmonetization.types.client_token.ClientToken"]
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateOneTimePriceRequest) -> dict:
    out: dict = {}
    import capo_appmonetization.types.one_time_price_definition

    out["definition"] = (
        capo_appmonetization.types.one_time_price_definition.serialize_json(
            value["definition"]
        )
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> UpdateOneTimePriceRequest:
    out: UpdateOneTimePriceRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("oneTimePriceId") is not None:
        out["one_time_price_id"] = data["oneTimePriceId"]
    else:
        out["one_time_price_id"] = ""
    if data.get("definition") is not None:
        import capo_appmonetization.types.one_time_price_definition

        out["definition"] = (
            capo_appmonetization.types.one_time_price_definition.deserialize_json(
                data["definition"]
            )
        )
    else:
        raise DeserializationError("UpdateOneTimePriceRequest.definition required")
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
