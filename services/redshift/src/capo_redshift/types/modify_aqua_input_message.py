"""Generated from Smithy shape ``com.amazonaws.redshift#ModifyAquaInputMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.aqua_configuration_status
    import capo_redshift.types.string


class ModifyAquaInputMessage(TypedDict, closed=True):
    cluster_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>The identifier of the cluster to be modified.</p>"""
    aqua_configuration_status: NotRequired[
        "capo_redshift.types.aqua_configuration_status.AquaConfigurationStatus"
    ]
    """<p>This parameter is retired. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator).</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyAquaInputMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cluster_identifier" in value:
        pairs.append(
            (f"{key_prefix}ClusterIdentifier", str(value["cluster_identifier"]))
        )
    if "aqua_configuration_status" in value:
        import capo_redshift.types.aqua_configuration_status

        capo_redshift.types.aqua_configuration_status._serialize_query(
            value["aqua_configuration_status"],
            pairs,
            f"{key_prefix}AquaConfigurationStatus",
        )
