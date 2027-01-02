"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeInputDeviceThumbnailRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.accept_header


class DescribeInputDeviceThumbnailRequest(TypedDict, closed=True):
    input_device_id: "capo_medialive.types.__string.__string"
    """The unique ID of this input device. For example, hd-123456789abcdef."""
    accept: NotRequired["capo_medialive.types.accept_header.AcceptHeader"]
    """The HTTP Accept header. Indicates the requested type for the thumbnail."""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeInputDeviceThumbnailRequest) -> dict:
    out: dict = {}
    return out
