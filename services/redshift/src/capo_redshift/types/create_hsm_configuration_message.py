"""Generated from Smithy shape ``com.amazonaws.redshift#CreateHsmConfigurationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string
    import capo_redshift.types.tag_list


class CreateHsmConfigurationMessage(TypedDict, closed=True):
    hsm_configuration_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>The identifier to be assigned to the new Amazon Redshift HSM configuration.</p>"""
    description: NotRequired["capo_redshift.types.string.String"]
    """<p>A text description of the HSM configuration to be created.</p>"""
    hsm_ip_address: NotRequired["capo_redshift.types.string.String"]
    """<p>The IP address that the Amazon Redshift cluster must use to access the HSM.</p>"""
    hsm_partition_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the partition in the HSM where the Amazon Redshift clusters will store their database encryption keys.</p>"""
    hsm_partition_password: NotRequired["capo_redshift.types.string.String"]
    """<p>The password required to access the HSM partition.</p>"""
    hsm_server_public_certificate: NotRequired["capo_redshift.types.string.String"]
    """<p>The HSMs public certificate file. When using Cloud HSM, the file name is server.pem.</p>"""
    tags: NotRequired["capo_redshift.types.tag_list.TagList"]
    """<p>A list of tag instances.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateHsmConfigurationMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "hsm_configuration_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}HsmConfigurationIdentifier",
                str(value["hsm_configuration_identifier"]),
            )
        )
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "hsm_ip_address" in value:
        pairs.append((f"{key_prefix}HsmIpAddress", str(value["hsm_ip_address"])))
    if "hsm_partition_name" in value:
        pairs.append(
            (f"{key_prefix}HsmPartitionName", str(value["hsm_partition_name"]))
        )
    if "hsm_partition_password" in value:
        pairs.append(
            (f"{key_prefix}HsmPartitionPassword", str(value["hsm_partition_password"]))
        )
    if "hsm_server_public_certificate" in value:
        pairs.append(
            (
                f"{key_prefix}HsmServerPublicCertificate",
                str(value["hsm_server_public_certificate"]),
            )
        )
    if "tags" in value:
        import capo_redshift.types.tag_list

        capo_redshift.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
