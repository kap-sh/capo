"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#NetworkFilesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.network_file_blob

NetworkFilesList: TypeAlias = list[
    "capo_iotfleetwise.types.network_file_blob.NetworkFileBlob"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: NetworkFilesList) -> list:
    import capo_iotfleetwise.types.network_file_blob

    out: list = []
    for item in value:
        out.append(
            capo_iotfleetwise.types.network_file_blob._serialize_aws_json_1_0(item)
        )
    return out
