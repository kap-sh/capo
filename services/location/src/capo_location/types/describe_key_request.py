"""Generated from Smithy shape ``com.amazonaws.location#DescribeKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_location.types.resource_name


class DescribeKeyRequest(TypedDict, closed=True):
    key_name: "capo_location.types.resource_name.ResourceName"
    """<p>The name of the API key resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeKeyRequest) -> dict:
    out: dict = {}
    return out
