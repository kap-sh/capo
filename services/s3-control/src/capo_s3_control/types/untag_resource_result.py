"""Generated from Smithy shape ``com.amazonaws.s3control#UntagResourceResult``."""

from typing_extensions import TypedDict

from capo_s3_control._protocol.xml import Element


class UntagResourceResult(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> UntagResourceResult:
    out: UntagResourceResult = {}  # type: ignore[typeddict-item]
    return out
