"""Generated from Smithy shape ``com.amazonaws.s3control#DeleteAccessGrantsInstanceResourcePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.account_id


class DeleteAccessGrantsInstanceResourcePolicyRequest(TypedDict, closed=True):
    account_id: "capo_s3_control.types.account_id.AccountId"
    """<p>The Amazon Web Services account ID of the S3 Access Grants instance.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: DeleteAccessGrantsInstanceResourcePolicyRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
