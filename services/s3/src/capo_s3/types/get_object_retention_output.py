"""Generated from Smithy shape ``com.amazonaws.s3#GetObjectRetentionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.object_lock_retention


class GetObjectRetentionOutput(TypedDict, closed=True):
    retention: NotRequired["capo_s3.types.object_lock_retention.ObjectLockRetention"]
    """<p>The container element for an object's retention settings.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetObjectRetentionOutput:
    out: GetObjectRetentionOutput = {}  # type: ignore[typeddict-item]
    child_retention = el.find("Retention")
    if child_retention is not None:
        import capo_s3.types.object_lock_retention

        out["retention"] = capo_s3.types.object_lock_retention._deserialize_xml(
            child_retention
        )
    return out
