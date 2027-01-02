"""Generated from Smithy shape ``com.amazonaws.s3#RestoreObjectOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.request_charged
    import capo_s3.types.restore_output_path


class RestoreObjectOutput(TypedDict, closed=True):
    request_charged: NotRequired["capo_s3.types.request_charged.RequestCharged"]
    restore_output_path: NotRequired[
        "capo_s3.types.restore_output_path.RestoreOutputPath"
    ]
    """<p>Indicates the path in the provided S3 output location where Select results will be restored to.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> RestoreObjectOutput:
    out: RestoreObjectOutput = {}  # type: ignore[typeddict-item]
    return out
