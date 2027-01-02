"""Generated from Smithy shape ``com.amazonaws.glue#SyncConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.assets_sync_configuration
    import capo_glue.types.iam_role_arn
    import capo_glue.types.lineage_sync_configuration


class SyncConfiguration(TypedDict, closed=True):
    role_arn: "capo_glue.types.iam_role_arn.IAMRoleArn"
    """<p>The ARN of the IAM role that Glue assumes to synchronize the federated catalog.</p>"""
    assets_sync_configuration: NotRequired[
        "capo_glue.types.assets_sync_configuration.AssetsSyncConfiguration"
    ]
    """<p>Configuration for synchronizing assets, such as databases and tables.</p>"""
    lineage_sync_configuration: NotRequired[
        "capo_glue.types.lineage_sync_configuration.LineageSyncConfiguration"
    ]
    """<p>Configuration for synchronizing lineage.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SyncConfiguration) -> dict:
    out: dict = {}
    out["RoleArn"] = value["role_arn"]
    if "assets_sync_configuration" in value:
        import capo_glue.types.assets_sync_configuration

        out["AssetsSyncConfiguration"] = (
            capo_glue.types.assets_sync_configuration._serialize_aws_json_1_1(
                value["assets_sync_configuration"]
            )
        )
    if "lineage_sync_configuration" in value:
        import capo_glue.types.lineage_sync_configuration

        out["LineageSyncConfiguration"] = (
            capo_glue.types.lineage_sync_configuration._serialize_aws_json_1_1(
                value["lineage_sync_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> SyncConfiguration:
    out: SyncConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    else:
        out["role_arn"] = ""
    if data.get("AssetsSyncConfiguration") is not None:
        import capo_glue.types.assets_sync_configuration

        out["assets_sync_configuration"] = (
            capo_glue.types.assets_sync_configuration._deserialize_aws_json_1_1(
                data["AssetsSyncConfiguration"]
            )
        )
    if data.get("LineageSyncConfiguration") is not None:
        import capo_glue.types.lineage_sync_configuration

        out["lineage_sync_configuration"] = (
            capo_glue.types.lineage_sync_configuration._deserialize_aws_json_1_1(
                data["LineageSyncConfiguration"]
            )
        )
    return out
