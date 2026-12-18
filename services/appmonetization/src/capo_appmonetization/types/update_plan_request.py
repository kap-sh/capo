"""Generated from Smithy shape ``com.amazonaws.appmonetization#UpdatePlanRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.plan_definition
    import capo_appmonetization.types.plan_id


class UpdatePlanRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    plan_id: "capo_appmonetization.types.plan_id.PlanId"
    """The identifier of the plan. AWS App Monetization generates this value when you create the plan. It is unique within the app and is never reused. Treat it as opaque."""
    definition: "capo_appmonetization.types.plan_definition.PlanDefinition"
    """The plan's updated pricing and packaging definition."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdatePlanRequest) -> dict:
    out: dict = {}
    import capo_appmonetization.types.plan_definition

    out["definition"] = capo_appmonetization.types.plan_definition.serialize_json(
        value["definition"]
    )
    return out


def deserialize_json(data: dict) -> UpdatePlanRequest:
    out: UpdatePlanRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("planId") is not None:
        out["plan_id"] = data["planId"]
    else:
        out["plan_id"] = ""
    if data.get("definition") is not None:
        import capo_appmonetization.types.plan_definition

        out["definition"] = capo_appmonetization.types.plan_definition.deserialize_json(
            data["definition"]
        )
    else:
        raise DeserializationError("UpdatePlanRequest.definition required")
    return out
