"""Generated from Smithy shape ``com.amazonaws.sagemakeredge#Checksum``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_edge.types.checksum_string
    import capo_sagemaker_edge.types.checksum_type


class Checksum(TypedDict, closed=True):
    type: NotRequired["capo_sagemaker_edge.types.checksum_type.ChecksumType"]
    """<p>The type of the checksum.</p>"""
    sum: NotRequired["capo_sagemaker_edge.types.checksum_string.ChecksumString"]
    """<p>The checksum of the model.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Checksum:
    out: Checksum = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_sagemaker_edge.types.checksum_type

        out["type"] = capo_sagemaker_edge.types.checksum_type._deserialize_json(
            data["Type"]
        )
    if data.get("Sum") is not None:
        out["sum"] = data["Sum"]
    return out
