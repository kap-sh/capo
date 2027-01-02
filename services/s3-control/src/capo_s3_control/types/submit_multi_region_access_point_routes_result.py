"""Generated from Smithy shape ``com.amazonaws.s3control#SubmitMultiRegionAccessPointRoutesResult``."""

from typing_extensions import TypedDict

from capo_s3_control._protocol.xml import Element


class SubmitMultiRegionAccessPointRoutesResult(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> SubmitMultiRegionAccessPointRoutesResult:
    out: SubmitMultiRegionAccessPointRoutesResult = {}  # type: ignore[typeddict-item]
    return out
