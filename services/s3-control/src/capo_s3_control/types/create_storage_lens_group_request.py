"""Generated from Smithy shape ``com.amazonaws.s3control#CreateStorageLensGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.account_id
    import capo_s3_control.types.storage_lens_group
    import capo_s3_control.types.tag_list


class CreateStorageLensGroupRequest(TypedDict, closed=True):
    account_id: "capo_s3_control.types.account_id.AccountId"
    """<p> The Amazon Web Services account ID that the Storage Lens group is created from and associated with. </p>"""
    storage_lens_group: "capo_s3_control.types.storage_lens_group.StorageLensGroup"
    """<p> The Storage Lens group configuration. </p>"""
    tags: NotRequired["capo_s3_control.types.tag_list.TagList"]
    """<p> The Amazon Web Services resource tags that you're adding to your Storage Lens group. This parameter is optional. </p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: CreateStorageLensGroupRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_s3_control.types.storage_lens_group

    capo_s3_control.types.storage_lens_group._serialize_xml(
        value["storage_lens_group"], el, "StorageLensGroup"
    )
    if "tags" in value:
        import capo_s3_control.types.tag_list

        capo_s3_control.types.tag_list._serialize_xml(value["tags"], el, "Tags")
