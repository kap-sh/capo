"""Generated from Smithy shape ``com.amazonaws.dynamodb#DescribeGlobalTableSettingsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.replica_settings_description_list
    import capo_dynamodb.types.table_name


class DescribeGlobalTableSettingsOutput(TypedDict, closed=True):
    global_table_name: NotRequired["capo_dynamodb.types.table_name.TableName"]
    """<p>The name of the global table.</p>"""
    replica_settings: NotRequired[
        "capo_dynamodb.types.replica_settings_description_list.ReplicaSettingsDescriptionList"
    ]
    """<p>The Region-specific settings for the global table.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeGlobalTableSettingsOutput:
    out: DescribeGlobalTableSettingsOutput = {}  # type: ignore[typeddict-item]
    if data.get("GlobalTableName") is not None:
        out["global_table_name"] = data["GlobalTableName"]
    if data.get("ReplicaSettings") is not None:
        import capo_dynamodb.types.replica_settings_description_list

        out["replica_settings"] = (
            capo_dynamodb.types.replica_settings_description_list._deserialize_aws_json_1_0(
                data["ReplicaSettings"]
            )
        )
    return out
