"""Generated from Smithy shape ``com.amazonaws.drs#DescribeReplicationConfigurationTemplatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.pagination_token
    import capo_drs.types.replication_configuration_template_i_ds
    import capo_drs.types.strictly_positive_integer


class DescribeReplicationConfigurationTemplatesRequest(TypedDict, closed=True):
    replication_configuration_template_i_ds: NotRequired[
        "capo_drs.types.replication_configuration_template_i_ds.ReplicationConfigurationTemplateIDs"
    ]
    """<p>The IDs of the Replication Configuration Templates to retrieve. An empty list means all Replication Configuration Templates.</p>"""
    max_results: NotRequired[
        "capo_drs.types.strictly_positive_integer.StrictlyPositiveInteger"
    ]
    """<p>Maximum number of Replication Configuration Templates to retrieve.</p>"""
    next_token: NotRequired["capo_drs.types.pagination_token.PaginationToken"]
    """<p>The token of the next Replication Configuration Template to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeReplicationConfigurationTemplatesRequest) -> dict:
    out: dict = {}
    if "replication_configuration_template_i_ds" in value:
        import capo_drs.types.replication_configuration_template_i_ds

        out["replicationConfigurationTemplateIDs"] = (
            capo_drs.types.replication_configuration_template_i_ds._serialize_json(
                value["replication_configuration_template_i_ds"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
