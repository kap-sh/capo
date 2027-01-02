"""Generated from Smithy shape ``com.amazonaws.s3control#DescribeMultiRegionAccessPointOperationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.async_operation


class DescribeMultiRegionAccessPointOperationResult(TypedDict, closed=True):
    async_operation: NotRequired["capo_s3_control.types.async_operation.AsyncOperation"]
    """<p>A container element containing the details of the asynchronous operation.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DescribeMultiRegionAccessPointOperationResult:
    out: DescribeMultiRegionAccessPointOperationResult = {}  # type: ignore[typeddict-item]
    child_async_operation = el.find("AsyncOperation")
    if child_async_operation is not None:
        import capo_s3_control.types.async_operation

        out["async_operation"] = capo_s3_control.types.async_operation._deserialize_xml(
            child_async_operation
        )
    return out
