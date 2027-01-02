"""Generated from Smithy shape ``com.amazonaws.s3control#PutStorageLensConfigurationTaggingResult``."""

from typing_extensions import TypedDict

from capo_s3_control._protocol.xml import Element


class PutStorageLensConfigurationTaggingResult(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> PutStorageLensConfigurationTaggingResult:
    out: PutStorageLensConfigurationTaggingResult = {}  # type: ignore[typeddict-item]
    return out
