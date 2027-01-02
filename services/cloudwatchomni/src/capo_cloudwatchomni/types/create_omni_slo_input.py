"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CreateOmniSloInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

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
def _serialize_cbor(value: CreateOmniSloInput) -> dict:
    out: dict = {}
    out["spaceId"] = value["space_id"]
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_cloudwatchomni.types.slo_service_attributes

    out["serviceAttributes"] = (
        capo_cloudwatchomni.types.slo_service_attributes._serialize_cbor(
            value["service_attributes"]
        )
    )
    import capo_cloudwatchomni.types.sli

    out["sli"] = capo_cloudwatchomni.types.sli._serialize_cbor(value["sli"])
    import capo_cloudwatchomni.types.slo_objective

    out["objective"] = capo_cloudwatchomni.types.slo_objective._serialize_cbor(
        value["objective"]
    )
    if "tags" in value:
        import capo_cloudwatchomni.types.tag_map

        out["tags"] = capo_cloudwatchomni.types.tag_map._serialize_cbor(value["tags"])
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
