"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CreateOmniSloInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.client_token
    import capo_cloudwatchomni.types.sli
    import capo_cloudwatchomni.types.slo_description
    import capo_cloudwatchomni.types.slo_name
    import capo_cloudwatchomni.types.slo_objective
    import capo_cloudwatchomni.types.slo_service_attributes
    import capo_cloudwatchomni.types.space_id
    import capo_cloudwatchomni.types.tag_map


class CreateOmniSloInput(TypedDict, closed=True):
    space_id: "capo_cloudwatchomni.types.space_id.SpaceId"
    """The unique ID of the space to create the SLO in."""
    name: "capo_cloudwatchomni.types.slo_name.SloName"
    """The display name of the SLO. Not unique within a space; the sloId returned in the response identifies the SLO."""
    description: NotRequired["capo_cloudwatchomni.types.slo_description.SloDescription"]
    """An optional description of the SLO."""
    service_attributes: (
        "capo_cloudwatchomni.types.slo_service_attributes.SloServiceAttributes"
    )
    """The service the SLO is about. Descriptive only: it is not checked against the SLI and never used for authorization."""
    sli: "capo_cloudwatchomni.types.sli.Sli"
    """What the SLO measures."""
    objective: "capo_cloudwatchomni.types.slo_objective.SloObjective"
    """The reliability target, the warning threshold and the window the target is measured over."""
    tags: NotRequired["capo_cloudwatchomni.types.tag_map.TagMap"]
    """The tags to associate with the SLO."""
    client_token: NotRequired["capo_cloudwatchomni.types.client_token.ClientToken"]
    """Idempotency token for safe retries. Retrying with the same token returns the original SLO instead of creating a duplicate."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateOmniSloInput) -> dict:
    out: dict = {}
    out["spaceId"] = value["space_id"]
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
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
    if "tags" in value:
        import capo_cloudwatchomni.types.tag_map

        out["tags"] = capo_cloudwatchomni.types.tag_map.serialize_cbor(value["tags"])
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_cbor(data: dict) -> CreateOmniSloInput:
    out: CreateOmniSloInput = {}  # type: ignore[typeddict-item]
    if data.get("spaceId") is not None:
        out["space_id"] = data["spaceId"]
    else:
        out["space_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("serviceAttributes") is not None:
        import capo_cloudwatchomni.types.slo_service_attributes

        out["service_attributes"] = (
            capo_cloudwatchomni.types.slo_service_attributes.deserialize_cbor(
                data["serviceAttributes"]
            )
        )
    else:
        raise DeserializationError("CreateOmniSloInput.service_attributes required")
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
        raise DeserializationError("CreateOmniSloInput.objective required")
    if data.get("tags") is not None:
        import capo_cloudwatchomni.types.tag_map

        out["tags"] = capo_cloudwatchomni.types.tag_map.deserialize_cbor(data["tags"])
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
