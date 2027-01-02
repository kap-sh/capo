"""Generated from Smithy shape ``com.amazonaws.s3control#PutJobTaggingResult``."""

from typing_extensions import TypedDict

from capo_s3_control._protocol.xml import Element


class PutJobTaggingResult(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> PutJobTaggingResult:
    out: PutJobTaggingResult = {}  # type: ignore[typeddict-item]
    return out
