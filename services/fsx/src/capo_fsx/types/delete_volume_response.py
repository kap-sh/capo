"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteVolumeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.delete_volume_ontap_response
    import capo_fsx.types.volume_id
    import capo_fsx.types.volume_lifecycle


class DeleteVolumeResponse(TypedDict, closed=True):
    volume_id: NotRequired["capo_fsx.types.volume_id.VolumeId"]
    """<p>The ID of the volume that's being deleted.</p>"""
    lifecycle: NotRequired["capo_fsx.types.volume_lifecycle.VolumeLifecycle"]
    """<p>The lifecycle state of the volume being deleted. If the <code>DeleteVolume</code> operation is successful, this value is <code>DELETING</code>.</p>"""
    ontap_response: NotRequired[
        "capo_fsx.types.delete_volume_ontap_response.DeleteVolumeOntapResponse"
    ]
    """<p>Returned after a <code>DeleteVolume</code> request, showing the status of the delete request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteVolumeResponse:
    out: DeleteVolumeResponse = {}  # type: ignore[typeddict-item]
    if data.get("VolumeId") is not None:
        out["volume_id"] = data["VolumeId"]
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.volume_lifecycle

        out["lifecycle"] = capo_fsx.types.volume_lifecycle._deserialize_aws_json_1_1(
            data["Lifecycle"]
        )
    if data.get("OntapResponse") is not None:
        import capo_fsx.types.delete_volume_ontap_response

        out["ontap_response"] = (
            capo_fsx.types.delete_volume_ontap_response._deserialize_aws_json_1_1(
                data["OntapResponse"]
            )
        )
    return out
