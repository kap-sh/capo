"""Generated from Smithy shape ``com.amazonaws.redshift#HsmConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.string
    import capo_redshift.types.tag_list


class HsmConfiguration(TypedDict, closed=True):
    hsm_configuration_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the Amazon Redshift HSM configuration.</p>"""
    description: NotRequired["capo_redshift.types.string.String"]
    """<p>A text description of the HSM configuration.</p>"""
    hsm_ip_address: NotRequired["capo_redshift.types.string.String"]
    """<p>The IP address that the Amazon Redshift cluster must use to access the HSM.</p>"""
    hsm_partition_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the partition in the HSM where the Amazon Redshift clusters will store their database encryption keys.</p>"""
    tags: NotRequired["capo_redshift.types.tag_list.TagList"]
    """<p>The list of tags for the HSM configuration.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> HsmConfiguration:
    out: HsmConfiguration = {}  # type: ignore[typeddict-item]
    child_hsm_configuration_identifier = el.find("HsmConfigurationIdentifier")
    if child_hsm_configuration_identifier is not None:
        out["hsm_configuration_identifier"] = str(
            child_hsm_configuration_identifier.text or ""
        )
    child_description = el.find("Description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_hsm_ip_address = el.find("HsmIpAddress")
    if child_hsm_ip_address is not None:
        out["hsm_ip_address"] = str(child_hsm_ip_address.text or "")
    child_hsm_partition_name = el.find("HsmPartitionName")
    if child_hsm_partition_name is not None:
        out["hsm_partition_name"] = str(child_hsm_partition_name.text or "")
    child_tags = el.find("Tags")
    if child_tags is not None:
        import capo_redshift.types.tag_list

        out["tags"] = capo_redshift.types.tag_list._deserialize_query(child_tags)
    return out
