"""Generated from Smithy shape ``com.amazonaws.panorama#DescribeApplicationInstanceDetailsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.application_instance_id


class DescribeApplicationInstanceDetailsRequest(TypedDict, closed=True):
    application_instance_id: (
        "capo_panorama.types.application_instance_id.ApplicationInstanceId"
    )
    """<p>The application instance's ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeApplicationInstanceDetailsRequest) -> dict:
    out: dict = {}
    return out
