"""Generated from Smithy shape ``com.amazonaws.s3control#DeleteAccessGrantRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.access_grant_id
    import capo_s3_control.types.account_id


class DeleteAccessGrantRequest(TypedDict, closed=True):
    account_id: "capo_s3_control.types.account_id.AccountId"
    """<p>The Amazon Web Services account ID of the S3 Access Grants instance.</p>"""
    access_grant_id: "capo_s3_control.types.access_grant_id.AccessGrantId"
    """<p>The ID of the access grant. S3 Access Grants auto-generates this ID when you create the access grant.</p>"""


# --- restXml ser/de ---
def serialize_xml(value: DeleteAccessGrantRequest, parent: Element, tag: str) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> DeleteAccessGrantRequest:
    out: DeleteAccessGrantRequest = {}  # type: ignore[typeddict-item]
    child_access_grant_id = el.find("AccessGrantId")
    if child_access_grant_id is not None:
        out["access_grant_id"] = str(child_access_grant_id.text or "")
    else:
        out["access_grant_id"] = ""
    return out
