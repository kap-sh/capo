"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeOfferingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class DescribeOfferingRequest(TypedDict, closed=True):
    offering_id: "capo_medialive.types.__string.__string"
    """Unique offering ID, e.g. '87654321'"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeOfferingRequest) -> dict:
    out: dict = {}
    return out
