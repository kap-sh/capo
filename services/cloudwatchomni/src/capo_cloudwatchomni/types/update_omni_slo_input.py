"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#UpdateOmniSloInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.sli
    import capo_cloudwatchomni.types.slo_description
    import capo_cloudwatchomni.types.slo_id
    import capo_cloudwatchomni.types.slo_name
    import capo_cloudwatchomni.types.slo_objective
    import capo_cloudwatchomni.types.slo_service_attributes
    import capo_cloudwatchomni.types.space_id


class UpdateOmniSloInput(TypedDict, closed=True):
    space_id: "capo_cloudwatchomni.types.space_id.SpaceId"
    """The unique ID of the space that owns the SLO."""
    slo_id: "capo_cloudwatchomni.types.slo_id.SloId"
    """The SLO to update."""
    name: NotRequired["capo_cloudwatchomni.types.slo_name.SloName"]
    """A new display name. Renaming never changes the sloId or the ARN."""
    description: NotRequired["capo_cloudwatchomni.types.slo_description.SloDescription"]
    """A new description."""
    service_attributes: NotRequired[
        "capo_cloudwatchomni.types.slo_service_attributes.SloServiceAttributes"
    ]
    """Replaces the whole service attributes block, so resend every member to keep. Omit it to leave the stored attributes unchanged."""
    sli: NotRequired["capo_cloudwatchomni.types.sli.Sli"]
    """Replaces the whole SLI. Starts a new revision."""
    objective: NotRequired["capo_cloudwatchomni.types.slo_objective.SloObjective"]
    """Replaces the whole objective, including the time window, so resend every member to keep. The error budget is recomputed from the stored window totals; no new revision starts."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateOmniSloInput) -> dict:
    out: dict = {}
    out["spaceId"] = value["space_id"]
    out["sloId"] = value["slo_id"]
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "service_attributes" in value:
        import capo_cloudwatchomni.types.slo_service_attributes

        out["serviceAttributes"] = (
            capo_cloudwatchomni.types.slo_service_attributes._serialize_cbor(
                value["service_attributes"]
            )
        )
    if "sli" in value:
        import capo_cloudwatchomni.types.sli

        out["sli"] = capo_cloudwatchomni.types.sli._serialize_cbor(value["sli"])
    if "objective" in value:
        import capo_cloudwatchomni.types.slo_objective

        out["objective"] = capo_cloudwatchomni.types.slo_objective._serialize_cbor(
            value["objective"]
        )
    return out
