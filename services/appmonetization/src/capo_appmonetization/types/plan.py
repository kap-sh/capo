"""Generated from Smithy shape ``com.amazonaws.appmonetization#Plan``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.plan_definition
    import capo_appmonetization.types.plan_id
    import capo_appmonetization.types.plan_stage
    import capo_appmonetization.types.resource_arn
    import capo_appmonetization.types.timestamp


class Plan(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app the plan belongs to."""
    plan_id: "capo_appmonetization.types.plan_id.PlanId"
    """The identifier of the plan. AWS App Monetization generates this value when the plan is created. It is unique within the app and is never reused. Treat it as opaque."""
    definition: "capo_appmonetization.types.plan_definition.PlanDefinition"
    """The plan's pricing and packaging definition."""
    stage: NotRequired["capo_appmonetization.types.plan_stage.PlanStage"]
    """The offering stage the plan was read from."""
    created_at: NotRequired["capo_appmonetization.types.timestamp.Timestamp"]
    """The time the plan was created."""
    updated_at: NotRequired["capo_appmonetization.types.timestamp.Timestamp"]
    """The time the plan was last updated."""
    arn: NotRequired["capo_appmonetization.types.resource_arn.ResourceArn"]
    """The Amazon Resource Name (ARN) of the plan."""


# --- restJson1 ser/de ---
def serialize_json(value: Plan) -> dict:
    out: dict = {}
    out["appId"] = value["app_id"]
    out["planId"] = value["plan_id"]
    import capo_appmonetization.types.plan_definition

    out["definition"] = capo_appmonetization.types.plan_definition.serialize_json(
        value["definition"]
    )
    if "stage" in value:
        import capo_appmonetization.types.plan_stage

        out["stage"] = capo_appmonetization.types.plan_stage.serialize_json(
            value["stage"]
        )
    if "created_at" in value:
        import capo_appmonetization.types.timestamp

        out["createdAt"] = capo_appmonetization.types.timestamp.serialize_json(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_appmonetization.types.timestamp

        out["updatedAt"] = capo_appmonetization.types.timestamp.serialize_json(
            value["updated_at"]
        )
    if "arn" in value:
        out["arn"] = value["arn"]
    return out


def deserialize_json(data: dict) -> Plan:
    out: Plan = {}  # type: ignore[typeddict-item]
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
        raise DeserializationError("Plan.definition required")
    if data.get("stage") is not None:
        import capo_appmonetization.types.plan_stage

        out["stage"] = capo_appmonetization.types.plan_stage.deserialize_json(
            data["stage"]
        )
    if data.get("createdAt") is not None:
        import capo_appmonetization.types.timestamp

        out["created_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_appmonetization.types.timestamp

        out["updated_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["updatedAt"]
        )
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
