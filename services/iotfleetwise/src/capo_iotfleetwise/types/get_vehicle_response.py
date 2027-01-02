"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#GetVehicleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.arn
    import capo_iotfleetwise.types.attributes_map
    import capo_iotfleetwise.types.state_template_associations
    import capo_iotfleetwise.types.timestamp
    import capo_iotfleetwise.types.vehicle_name


class GetVehicleResponse(TypedDict, closed=True):
    vehicle_name: NotRequired["capo_iotfleetwise.types.vehicle_name.vehicleName"]
    """<p>The ID of the vehicle.</p>"""
    arn: NotRequired["capo_iotfleetwise.types.arn.arn"]
    """<p> The Amazon Resource Name (ARN) of the vehicle to retrieve information about. </p>"""
    model_manifest_arn: NotRequired["capo_iotfleetwise.types.arn.arn"]
    """<p> The ARN of a vehicle model (model manifest) associated with the vehicle. </p>"""
    decoder_manifest_arn: NotRequired["capo_iotfleetwise.types.arn.arn"]
    """<p> The ARN of a decoder manifest associated with the vehicle. </p>"""
    attributes: NotRequired["capo_iotfleetwise.types.attributes_map.attributesMap"]
    """<p>Static information about a vehicle in a key-value pair. For example:</p> <p> <code>"engineType"</code> : <code>"1.3 L R2"</code> </p>"""
    state_templates: NotRequired[
        "capo_iotfleetwise.types.state_template_associations.StateTemplateAssociations"
    ]
    """<p>State templates associated with the vehicle.</p>"""
    creation_time: NotRequired["capo_iotfleetwise.types.timestamp.timestamp"]
    """<p> The time the vehicle was created in seconds since epoch (January 1, 1970 at midnight UTC time). </p>"""
    last_modification_time: NotRequired["capo_iotfleetwise.types.timestamp.timestamp"]
    """<p> The time the vehicle was last updated in seconds since epoch (January 1, 1970 at midnight UTC time). </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetVehicleResponse:
    out: GetVehicleResponse = {}  # type: ignore[typeddict-item]
    if data.get("vehicleName") is not None:
        out["vehicle_name"] = data["vehicleName"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("modelManifestArn") is not None:
        out["model_manifest_arn"] = data["modelManifestArn"]
    if data.get("decoderManifestArn") is not None:
        out["decoder_manifest_arn"] = data["decoderManifestArn"]
    if data.get("attributes") is not None:
        import capo_iotfleetwise.types.attributes_map

        out["attributes"] = (
            capo_iotfleetwise.types.attributes_map._deserialize_aws_json_1_0(
                data["attributes"]
            )
        )
    if data.get("stateTemplates") is not None:
        import capo_iotfleetwise.types.state_template_associations

        out["state_templates"] = (
            capo_iotfleetwise.types.state_template_associations._deserialize_aws_json_1_0(
                data["stateTemplates"]
            )
        )
    if data.get("creationTime") is not None:
        import capo_iotfleetwise.types.timestamp

        out["creation_time"] = (
            capo_iotfleetwise.types.timestamp._deserialize_aws_json_1_0(
                data["creationTime"]
            )
        )
    if data.get("lastModificationTime") is not None:
        import capo_iotfleetwise.types.timestamp

        out["last_modification_time"] = (
            capo_iotfleetwise.types.timestamp._deserialize_aws_json_1_0(
                data["lastModificationTime"]
            )
        )
    return out
