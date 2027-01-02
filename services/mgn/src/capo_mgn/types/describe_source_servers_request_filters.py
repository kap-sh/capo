"""Generated from Smithy shape ``com.amazonaws.mgn#DescribeSourceServersRequestFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.describe_source_servers_request_application_i_ds
    import capo_mgn.types.describe_source_servers_request_filters_i_ds
    import capo_mgn.types.life_cycle_states
    import capo_mgn.types.replication_types


class DescribeSourceServersRequestFilters(TypedDict, closed=True):
    source_server_i_ds: NotRequired[
        "capo_mgn.types.describe_source_servers_request_filters_i_ds.DescribeSourceServersRequestFiltersIDs"
    ]
    """<p>Request to filter Source Servers list by Source Server ID.</p>"""
    is_archived: NotRequired["bool"]
    """<p>Request to filter Source Servers list by archived.</p>"""
    replication_types: NotRequired["capo_mgn.types.replication_types.ReplicationTypes"]
    """<p>Request to filter Source Servers list by replication type.</p>"""
    life_cycle_states: NotRequired["capo_mgn.types.life_cycle_states.LifeCycleStates"]
    """<p>Request to filter Source Servers list by life cycle states.</p>"""
    application_i_ds: NotRequired[
        "capo_mgn.types.describe_source_servers_request_application_i_ds.DescribeSourceServersRequestApplicationIDs"
    ]
    """<p>Request to filter Source Servers list by application IDs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeSourceServersRequestFilters) -> dict:
    out: dict = {}
    if "source_server_i_ds" in value:
        import capo_mgn.types.describe_source_servers_request_filters_i_ds

        out["sourceServerIDs"] = (
            capo_mgn.types.describe_source_servers_request_filters_i_ds._serialize_json(
                value["source_server_i_ds"]
            )
        )
    if "is_archived" in value:
        out["isArchived"] = value["is_archived"]
    if "replication_types" in value:
        import capo_mgn.types.replication_types

        out["replicationTypes"] = capo_mgn.types.replication_types._serialize_json(
            value["replication_types"]
        )
    if "life_cycle_states" in value:
        import capo_mgn.types.life_cycle_states

        out["lifeCycleStates"] = capo_mgn.types.life_cycle_states._serialize_json(
            value["life_cycle_states"]
        )
    if "application_i_ds" in value:
        import capo_mgn.types.describe_source_servers_request_application_i_ds

        out["applicationIDs"] = (
            capo_mgn.types.describe_source_servers_request_application_i_ds._serialize_json(
                value["application_i_ds"]
            )
        )
    return out
