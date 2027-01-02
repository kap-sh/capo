"""Generated from Smithy shape ``com.amazonaws.drs#DescribeRecoveryInstancesRequestFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.recovery_instance_i_ds
    import capo_drs.types.source_server_i_ds


class DescribeRecoveryInstancesRequestFilters(TypedDict, closed=True):
    recovery_instance_i_ds: NotRequired[
        "capo_drs.types.recovery_instance_i_ds.RecoveryInstanceIDs"
    ]
    """<p>An array of Recovery Instance IDs that should be returned. An empty array means all Recovery Instances.</p>"""
    source_server_i_ds: NotRequired["capo_drs.types.source_server_i_ds.SourceServerIDs"]
    """<p>An array of Source Server IDs for which associated Recovery Instances should be returned.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeRecoveryInstancesRequestFilters) -> dict:
    out: dict = {}
    if "recovery_instance_i_ds" in value:
        import capo_drs.types.recovery_instance_i_ds

        out["recoveryInstanceIDs"] = (
            capo_drs.types.recovery_instance_i_ds._serialize_json(
                value["recovery_instance_i_ds"]
            )
        )
    if "source_server_i_ds" in value:
        import capo_drs.types.source_server_i_ds

        out["sourceServerIDs"] = capo_drs.types.source_server_i_ds._serialize_json(
            value["source_server_i_ds"]
        )
    return out
