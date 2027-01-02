"""Generated from Smithy shape ``com.amazonaws.efs#DescribeReplicationConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.replication_configuration_descriptions
    import capo_efs.types.token


class DescribeReplicationConfigurationsResponse(TypedDict, closed=True):
    replications: NotRequired[
        "capo_efs.types.replication_configuration_descriptions.ReplicationConfigurationDescriptions"
    ]
    """<p>The collection of replication configurations that is returned.</p>"""
    next_token: NotRequired["capo_efs.types.token.Token"]
    """<p>You can use the <code>NextToken</code> from the previous response in a subsequent request to fetch the additional descriptions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeReplicationConfigurationsResponse:
    out: DescribeReplicationConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Replications") is not None:
        import capo_efs.types.replication_configuration_descriptions

        out["replications"] = (
            capo_efs.types.replication_configuration_descriptions._deserialize_json(
                data["Replications"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
