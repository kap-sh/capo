"""Generated from Smithy shape ``com.amazonaws.panorama#DescribeApplicationInstanceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.application_instance_id


class DescribeApplicationInstanceRequest(TypedDict, closed=True):
    application_instance_id: (
        "capo_panorama.types.application_instance_id.ApplicationInstanceId"
    )
    """<p>The application instance's ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeApplicationInstanceRequest) -> dict:
    out: dict = {}
    return out
