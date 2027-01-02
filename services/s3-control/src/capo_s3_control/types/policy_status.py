"""Generated from Smithy shape ``com.amazonaws.s3control#PolicyStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.is_public


class PolicyStatus(TypedDict, closed=True):
    is_public: "capo_s3_control.types.is_public.IsPublic"
    """<p></p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> PolicyStatus:
    out: PolicyStatus = {}  # type: ignore[typeddict-item]
    child_is_public = el.find("IsPublic")
    if child_is_public is not None:
        out["is_public"] = (child_is_public.text or "").lower() == "true"
    else:
        out["is_public"] = False
    return out
