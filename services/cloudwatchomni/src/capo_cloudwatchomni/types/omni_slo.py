"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#OmniSlo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.account_id
    import capo_cloudwatchomni.types.arn
    import capo_cloudwatchomni.types.sli
    import capo_cloudwatchomni.types.slo_description
    import capo_cloudwatchomni.types.slo_id
    import capo_cloudwatchomni.types.slo_name
    import capo_cloudwatchomni.types.slo_objective
    import capo_cloudwatchomni.types.slo_service_attributes
    import capo_cloudwatchomni.types.slo_state_info
    import capo_cloudwatchomni.types.space_id


class OmniSlo(TypedDict, closed=True):
    name: "capo_cloudwatchomni.types.slo_name.SloName"
    """The display name of the SLO."""
    slo_id: "capo_cloudwatchomni.types.slo_id.SloId"
    """The stable identifier of the SLO, used to address it in every operation."""
    description: NotRequired["capo_cloudwatchomni.types.slo_description.SloDescription"]
    """An optional description of the SLO."""
    account_id: "capo_cloudwatchomni.types.account_id.AccountId"
    """The AWS account ID that owns the SLO."""
    space_id: "capo_cloudwatchomni.types.space_id.SpaceId"
    """The ID of the space that owns the SLO."""
    service_attributes: NotRequired[
        "capo_cloudwatchomni.types.slo_service_attributes.SloServiceAttributes"
    ]
    """The service the SLO is about. Absent when the SLO has none. Descriptive only: never used for authorization."""
    sli: "capo_cloudwatchomni.types.sli.Sli"
    """What the SLO measures."""
    objective: "capo_cloudwatchomni.types.slo_objective.SloObjective"
    """The reliability target, the warning threshold and the window the target is measured over."""
    revision: "int"
    """Increments when the SLI changes, including its period length. Marks the point at which the window totals restarted."""
    state: NotRequired["capo_cloudwatchomni.types.slo_state_info.SloStateInfo"]
    """The current state of the SLO. Read-only and system-managed. Absent when the SLO has not been evaluated yet."""
    updated_at: "datetime.datetime"
    """The timestamp when the SLO was last updated."""
    slo_arn: "capo_cloudwatchomni.types.arn.Arn"
    """The Amazon Resource Name (ARN) of the SLO."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OmniSlo) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["sloId"] = value["slo_id"]
    if "description" in value:
        out["description"] = value["description"]
    out["accountId"] = value["account_id"]
    out["spaceId"] = value["space_id"]
    if "service_attributes" in value:
        import capo_cloudwatchomni.types.slo_service_attributes

        out["serviceAttributes"] = (
            capo_cloudwatchomni.types.slo_service_attributes.serialize_cbor(
                value["service_attributes"]
            )
        )
    import capo_cloudwatchomni.types.sli

    out["sli"] = capo_cloudwatchomni.types.sli.serialize_cbor(value["sli"])
    import capo_cloudwatchomni.types.slo_objective

    out["objective"] = capo_cloudwatchomni.types.slo_objective.serialize_cbor(
        value["objective"]
    )
    out["revision"] = value["revision"]
    if "state" in value:
        import capo_cloudwatchomni.types.slo_state_info

        out["state"] = capo_cloudwatchomni.types.slo_state_info.serialize_cbor(
            value["state"]
        )
    import capo_cloudwatchomni.types._prelude.timestamp

    out["updatedAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    out["sloArn"] = value["slo_arn"]
    return out


def deserialize_cbor(data: dict) -> OmniSlo:
    out: OmniSlo = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("sloId") is not None:
        out["slo_id"] = data["sloId"]
    else:
        out["slo_id"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    else:
        out["account_id"] = ""
    if data.get("spaceId") is not None:
        out["space_id"] = data["spaceId"]
    else:
        out["space_id"] = ""
    if data.get("serviceAttributes") is not None:
        import capo_cloudwatchomni.types.slo_service_attributes

        out["service_attributes"] = (
            capo_cloudwatchomni.types.slo_service_attributes.deserialize_cbor(
                data["serviceAttributes"]
            )
        )
    if data.get("sli") is not None:
        import capo_cloudwatchomni.types.sli

        out["sli"] = capo_cloudwatchomni.types.sli.deserialize_cbor(data["sli"])
    else:
        out["sli"] = {"$unknown": {"name": ""}}
    if data.get("objective") is not None:
        import capo_cloudwatchomni.types.slo_objective

        out["objective"] = capo_cloudwatchomni.types.slo_objective.deserialize_cbor(
            data["objective"]
        )
    else:
        raise DeserializationError("OmniSlo.objective required")
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    else:
        out["revision"] = 0
    if data.get("state") is not None:
        import capo_cloudwatchomni.types.slo_state_info

        out["state"] = capo_cloudwatchomni.types.slo_state_info.deserialize_cbor(
            data["state"]
        )
    if data.get("updatedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["updated_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("sloArn") is not None:
        out["slo_arn"] = data["sloArn"]
    else:
        out["slo_arn"] = ""
    return out
