"""Generated from Smithy shape ``com.amazonaws.s3#Initiator``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.display_name
    import capo_s3.types.id


class Initiator(TypedDict, closed=True):
    id: NotRequired["capo_s3.types.id.ID"]
    """<p>If the principal is an Amazon Web Services account, it provides the Canonical User ID. If the principal is an IAM User, it provides a user ARN value.</p> <note> <p> <b>Directory buckets</b> - If the principal is an Amazon Web Services account, it provides the Amazon Web Services account ID. If the principal is an IAM User, it provides a user ARN value.</p> </note>"""
    display_name: NotRequired["capo_s3.types.display_name.DisplayName"]
    """<p></p> <note> <p>This functionality is not supported for directory buckets.</p> </note>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> Initiator:
    out: Initiator = {}  # type: ignore[typeddict-item]
    child_id = el.find("ID")
    if child_id is not None:
        out["id"] = str(child_id.text or "")
    child_display_name = el.find("DisplayName")
    if child_display_name is not None:
        out["display_name"] = str(child_display_name.text or "")
    return out
