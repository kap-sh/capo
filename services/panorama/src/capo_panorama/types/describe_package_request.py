"""Generated from Smithy shape ``com.amazonaws.panorama#DescribePackageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.node_package_id


class DescribePackageRequest(TypedDict, closed=True):
    package_id: "capo_panorama.types.node_package_id.NodePackageId"
    """<p>The package's ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribePackageRequest) -> dict:
    out: dict = {}
    return out
