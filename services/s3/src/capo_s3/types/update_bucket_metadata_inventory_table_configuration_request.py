"""Generated from Smithy shape ``com.amazonaws.s3#UpdateBucketMetadataInventoryTableConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.account_id
    import capo_s3.types.bucket_name
    import capo_s3.types.checksum_algorithm
    import capo_s3.types.content_md5
    import capo_s3.types.inventory_table_configuration_updates


class UpdateBucketMetadataInventoryTableConfigurationRequest(TypedDict, closed=True):
    bucket: "capo_s3.types.bucket_name.BucketName"
    """<p> The general purpose bucket that corresponds to the metadata configuration that you want to enable or disable an inventory table for. </p>"""
    content_md5: NotRequired["capo_s3.types.content_md5.ContentMD5"]
    """<p> The <code>Content-MD5</code> header for the inventory table configuration. </p>"""
    checksum_algorithm: NotRequired[
        "capo_s3.types.checksum_algorithm.ChecksumAlgorithm"
    ]
    """<p> The checksum algorithm to use with your inventory table configuration. </p>"""
    inventory_table_configuration: "capo_s3.types.inventory_table_configuration_updates.InventoryTableConfigurationUpdates"
    """<p> The contents of your inventory table configuration. </p>"""
    expected_bucket_owner: NotRequired["capo_s3.types.account_id.AccountId"]
    """<p> The expected owner of the general purpose bucket that corresponds to the metadata table configuration that you want to enable or disable an inventory table for. </p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: UpdateBucketMetadataInventoryTableConfigurationRequest,
    parent: Element,
    tag: str,
) -> None:
    el = SubElement(parent, tag)
    import capo_s3.types.inventory_table_configuration_updates

    capo_s3.types.inventory_table_configuration_updates._serialize_xml(
        value["inventory_table_configuration"], el, "InventoryTableConfiguration"
    )
