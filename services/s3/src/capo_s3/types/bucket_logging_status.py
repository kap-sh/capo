"""Generated from Smithy shape ``com.amazonaws.s3#BucketLoggingStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.logging_enabled


class BucketLoggingStatus(TypedDict, closed=True):
    logging_enabled: NotRequired["capo_s3.types.logging_enabled.LoggingEnabled"]


# --- restXml ser/de ---
def _serialize_xml(value: BucketLoggingStatus, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "logging_enabled" in value:
        import capo_s3.types.logging_enabled

        capo_s3.types.logging_enabled._serialize_xml(
            value["logging_enabled"], el, "LoggingEnabled"
        )
