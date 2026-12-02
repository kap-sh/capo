"""Generated from Smithy shape ``com.amazonaws.appmonetization#OneTimePrice``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.one_time_price_definition
    import capo_appmonetization.types.one_time_price_id
    import capo_appmonetization.types.plan_stage
    import capo_appmonetization.types.resource_arn


class OneTimePrice(TypedDict, closed=True):
    arn: NotRequired["capo_appmonetization.types.resource_arn.ResourceArn"]
    """The Amazon Resource Name (ARN) of the one-time price."""
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app the one-time price belongs to."""
    one_time_price_id: "capo_appmonetization.types.one_time_price_id.OneTimePriceId"
    """The service-assigned ID of the one-time price."""
    definition: (
        "capo_appmonetization.types.one_time_price_definition.OneTimePriceDefinition"
    )
    """The definition of the one-time price, including its display name, price, metric, and credited capacity."""
    stage: NotRequired["capo_appmonetization.types.plan_stage.PlanStage"]
    """The offering stage the one-time price was read from."""


# --- restJson1 ser/de ---
def serialize_json(value: OneTimePrice) -> dict:
    out: dict = {}
    if "arn" in value:
        out["arn"] = value["arn"]
    out["appId"] = value["app_id"]
    out["oneTimePriceId"] = value["one_time_price_id"]
    import capo_appmonetization.types.one_time_price_definition

    out["definition"] = (
        capo_appmonetization.types.one_time_price_definition.serialize_json(
            value["definition"]
        )
    )
    if "stage" in value:
        import capo_appmonetization.types.plan_stage

        out["stage"] = capo_appmonetization.types.plan_stage.serialize_json(
            value["stage"]
        )
    return out


def deserialize_json(data: dict) -> OneTimePrice:
    out: OneTimePrice = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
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
        raise DeserializationError("OneTimePrice.definition required")
    if data.get("stage") is not None:
        import capo_appmonetization.types.plan_stage

        out["stage"] = capo_appmonetization.types.plan_stage.deserialize_json(
            data["stage"]
        )
    return out
