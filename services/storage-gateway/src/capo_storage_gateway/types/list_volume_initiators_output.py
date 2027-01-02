"""Generated from Smithy shape ``com.amazonaws.storagegateway#ListVolumeInitiatorsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.initiators


class ListVolumeInitiatorsOutput(TypedDict, closed=True):
    initiators: NotRequired["capo_storage_gateway.types.initiators.Initiators"]
    """<p>The host names and port numbers of all iSCSI initiators that are connected to the gateway.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListVolumeInitiatorsOutput:
    out: ListVolumeInitiatorsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Initiators") is not None:
        import capo_storage_gateway.types.initiators

        out["initiators"] = (
            capo_storage_gateway.types.initiators._deserialize_aws_json_1_1(
                data["Initiators"]
            )
        )
    return out
