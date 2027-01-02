"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsDmsReplicationInstanceReplicationSubnetGroupDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsDmsReplicationInstanceReplicationSubnetGroupDetails(TypedDict, closed=True):
    replication_subnet_group_identifier: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The identifier of the replication subnet group. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsDmsReplicationInstanceReplicationSubnetGroupDetails,
) -> dict:
    out: dict = {}
    if "replication_subnet_group_identifier" in value:
        out["ReplicationSubnetGroupIdentifier"] = value[
            "replication_subnet_group_identifier"
        ]
    return out


def _deserialize_json(
    data: dict,
) -> AwsDmsReplicationInstanceReplicationSubnetGroupDetails:
    out: AwsDmsReplicationInstanceReplicationSubnetGroupDetails = {}  # type: ignore[typeddict-item]
    if data.get("ReplicationSubnetGroupIdentifier") is not None:
        out["replication_subnet_group_identifier"] = data[
            "ReplicationSubnetGroupIdentifier"
        ]
    return out
