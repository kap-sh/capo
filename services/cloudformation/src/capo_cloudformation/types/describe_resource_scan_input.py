"""Generated from Smithy shape ``com.amazonaws.cloudformation#DescribeResourceScanInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.resource_scan_id


class DescribeResourceScanInput(TypedDict, closed=True):
    resource_scan_id: NotRequired[
        "capo_cloudformation.types.resource_scan_id.ResourceScanId"
    ]
    """<p>The Amazon Resource Name (ARN) of the resource scan.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeResourceScanInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_scan_id" in value:
        pairs.append((f"{key_prefix}ResourceScanId", str(value["resource_scan_id"])))
