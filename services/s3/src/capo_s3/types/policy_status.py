"""Generated from Smithy shape ``com.amazonaws.s3#PolicyStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.is_public


class PolicyStatus(TypedDict, closed=True):
    is_public: NotRequired["capo_s3.types.is_public.IsPublic"]
    """<p>The policy status for this bucket. <code>TRUE</code> indicates that this bucket is public. <code>FALSE</code> indicates that the bucket is not public.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> PolicyStatus:
    out: PolicyStatus = {}  # type: ignore[typeddict-item]
    child_is_public = el.find("IsPublic")
    if child_is_public is not None:
        out["is_public"] = (child_is_public.text or "").lower() == "true"
    return out
