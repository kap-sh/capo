"""Generated from Smithy shape ``com.amazonaws.s3#RenameObjectOutput``."""

from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element


class RenameObjectOutput(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> RenameObjectOutput:
    out: RenameObjectOutput = {}  # type: ignore[typeddict-item]
    return out
