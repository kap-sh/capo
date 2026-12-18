"""Generated from Smithy shape ``com.amazonaws.appmonetization#CreateOneTimePriceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.client_token
    import capo_appmonetization.types.one_time_price_definition
    import capo_appmonetization.types.tag_map


class CreateOneTimePriceRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app the one-time price belongs to."""
    definition: (
        "capo_appmonetization.types.one_time_price_definition.OneTimePriceDefinition"
    )
    """The definition of the one-time price to create, including its display name, price, metric, and credited capacity."""
    client_token: NotRequired["capo_appmonetization.types.client_token.ClientToken"]
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error."""
    tags: NotRequired["capo_appmonetization.types.tag_map.TagMap"]
    """Optional tags to add to the one-time price when it is created. Tagging on create also requires permission for appmonetization:TagResource."""


# --- restJson1 ser/de ---
def serialize_json(value: CreateOneTimePriceRequest) -> dict:
    out: dict = {}
    import capo_appmonetization.types.one_time_price_definition

    out["definition"] = (
        capo_appmonetization.types.one_time_price_definition.serialize_json(
            value["definition"]
        )
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_appmonetization.types.tag_map

        out["tags"] = capo_appmonetization.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> CreateOneTimePriceRequest:
    out: CreateOneTimePriceRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("definition") is not None:
        import capo_appmonetization.types.one_time_price_definition

        out["definition"] = (
            capo_appmonetization.types.one_time_price_definition.deserialize_json(
                data["definition"]
            )
        )
    else:
        raise DeserializationError("CreateOneTimePriceRequest.definition required")
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("tags") is not None:
        import capo_appmonetization.types.tag_map

        out["tags"] = capo_appmonetization.types.tag_map.deserialize_json(data["tags"])
    return out
