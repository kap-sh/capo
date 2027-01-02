"""Generated from Smithy shape ``com.amazonaws.s3#GetBucketLoggingOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.logging_enabled


class GetBucketLoggingOutput(TypedDict, closed=True):
    logging_enabled: NotRequired["capo_s3.types.logging_enabled.LoggingEnabled"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketLoggingOutput:
    out: GetBucketLoggingOutput = {}  # type: ignore[typeddict-item]
    child_logging_enabled = el.find("LoggingEnabled")
    if child_logging_enabled is not None:
        import capo_s3.types.logging_enabled

        out["logging_enabled"] = capo_s3.types.logging_enabled._deserialize_xml(
            child_logging_enabled
        )
    return out
