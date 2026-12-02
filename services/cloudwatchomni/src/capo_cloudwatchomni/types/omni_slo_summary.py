"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#OmniSloSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.arn
    import capo_cloudwatchomni.types.slo_id
    import capo_cloudwatchomni.types.slo_name
    import capo_cloudwatchomni.types.slo_objective
    import capo_cloudwatchomni.types.slo_service_attributes
    import capo_cloudwatchomni.types.slo_state_info
    import capo_cloudwatchomni.types.space_id


class OmniSloSummary(TypedDict, closed=True):
    name: "capo_cloudwatchomni.types.slo_name.SloName"
    """The display name of the SLO."""
    slo_id: "capo_cloudwatchomni.types.slo_id.SloId"
    """The stable identifier of the SLO."""
    space_id: "capo_cloudwatchomni.types.space_id.SpaceId"
    """The ID of the space that owns the SLO."""
    service_attributes: NotRequired[
        "capo_cloudwatchomni.types.slo_service_attributes.SloServiceAttributes"
    ]
    """The service the SLO is about. Absent when the SLO has none."""
    objective: NotRequired["capo_cloudwatchomni.types.slo_objective.SloObjective"]
    """The target, warning ratio and time window of the SLO, so a list page can show them without a GetOmniSlo per item."""
    state: NotRequired["capo_cloudwatchomni.types.slo_state_info.SloStateInfo"]
    """The current state of the SLO. Absent when the SLO has not been evaluated yet."""
    updated_at: "datetime.datetime"
    """The timestamp when the SLO was last updated."""
    slo_arn: "capo_cloudwatchomni.types.arn.Arn"
    """The Amazon Resource Name (ARN) of the SLO."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OmniSloSummary) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["sloId"] = value["slo_id"]
    out["spaceId"] = value["space_id"]
    if "service_attributes" in value:
        import capo_cloudwatchomni.types.slo_service_attributes

        out["serviceAttributes"] = (
            capo_cloudwatchomni.types.slo_service_attributes.serialize_cbor(
                value["service_attributes"]
            )
        )
    if "objective" in value:
        import capo_cloudwatchomni.types.slo_objective

        out["objective"] = capo_cloudwatchomni.types.slo_objective.serialize_cbor(
            value["objective"]
        )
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


def deserialize_cbor(data: dict) -> OmniSloSummary:
    out: OmniSloSummary = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("sloId") is not None:
        out["slo_id"] = data["sloId"]
    else:
        out["slo_id"] = ""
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
    if data.get("objective") is not None:
        import capo_cloudwatchomni.types.slo_objective

        out["objective"] = capo_cloudwatchomni.types.slo_objective.deserialize_cbor(
            data["objective"]
        )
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
