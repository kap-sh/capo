"""Generated from Smithy shape ``com.amazonaws.s3control#UpdateStorageLensGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.account_id
    import capo_s3_control.types.storage_lens_group
    import capo_s3_control.types.storage_lens_group_name


class UpdateStorageLensGroupRequest(TypedDict, closed=True):
    name: "capo_s3_control.types.storage_lens_group_name.StorageLensGroupName"
    """<p> The name of the Storage Lens group that you want to update. </p>"""
    account_id: "capo_s3_control.types.account_id.AccountId"
    """<p> The Amazon Web Services account ID of the Storage Lens group owner. </p>"""
    storage_lens_group: "capo_s3_control.types.storage_lens_group.StorageLensGroup"
    """<p> The JSON file that contains the Storage Lens group configuration. </p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: UpdateStorageLensGroupRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_s3_control.types.storage_lens_group

    capo_s3_control.types.storage_lens_group._serialize_xml(
        value["storage_lens_group"], el, "StorageLensGroup"
    )
