"""Generated from Smithy shape ``com.amazonaws.migrationhubrefactorspaces#EnvironmentVpc``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migration_hub_refactor_spaces.types.account_id
    import capo_migration_hub_refactor_spaces.types.cidr_blocks
    import capo_migration_hub_refactor_spaces.types.ec2_tag_value
    import capo_migration_hub_refactor_spaces.types.environment_id
    import capo_migration_hub_refactor_spaces.types.timestamp
    import capo_migration_hub_refactor_spaces.types.vpc_id


class EnvironmentVpc(TypedDict, closed=True):
    environment_id: NotRequired[
        "capo_migration_hub_refactor_spaces.types.environment_id.EnvironmentId"
    ]
    """<p>The unique identifier of the environment. </p>"""
    vpc_id: NotRequired["capo_migration_hub_refactor_spaces.types.vpc_id.VpcId"]
    """<p>The ID of the VPC. </p>"""
    account_id: NotRequired[
        "capo_migration_hub_refactor_spaces.types.account_id.AccountId"
    ]
    """<p>The Amazon Web Services account ID of the virtual private cloud (VPC) owner. </p>"""
    cidr_blocks: NotRequired[
        "capo_migration_hub_refactor_spaces.types.cidr_blocks.CidrBlocks"
    ]
    """<p>The list of Amazon Virtual Private Cloud (Amazon VPC) CIDR blocks. </p>"""
    vpc_name: NotRequired[
        "capo_migration_hub_refactor_spaces.types.ec2_tag_value.Ec2TagValue"
    ]
    """<p>The name of the VPC at the time it is added to the environment. </p>"""
    last_updated_time: NotRequired[
        "capo_migration_hub_refactor_spaces.types.timestamp.Timestamp"
    ]
    """<p>A timestamp that indicates when the VPC was last updated by the environment. </p>"""
    created_time: NotRequired[
        "capo_migration_hub_refactor_spaces.types.timestamp.Timestamp"
    ]
    """<p>A timestamp that indicates when the VPC is first added to the environment. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnvironmentVpc:
    out: EnvironmentVpc = {}  # type: ignore[typeddict-item]
    if data.get("EnvironmentId") is not None:
        out["environment_id"] = data["EnvironmentId"]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("CidrBlocks") is not None:
        import capo_migration_hub_refactor_spaces.types.cidr_blocks

        out["cidr_blocks"] = (
            capo_migration_hub_refactor_spaces.types.cidr_blocks._deserialize_json(
                data["CidrBlocks"]
            )
        )
    if data.get("VpcName") is not None:
        out["vpc_name"] = data["VpcName"]
    if data.get("LastUpdatedTime") is not None:
        import capo_migration_hub_refactor_spaces.types.timestamp

        out["last_updated_time"] = (
            capo_migration_hub_refactor_spaces.types.timestamp._deserialize_json(
                data["LastUpdatedTime"]
            )
        )
    if data.get("CreatedTime") is not None:
        import capo_migration_hub_refactor_spaces.types.timestamp

        out["created_time"] = (
            capo_migration_hub_refactor_spaces.types.timestamp._deserialize_json(
                data["CreatedTime"]
            )
        )
    return out
