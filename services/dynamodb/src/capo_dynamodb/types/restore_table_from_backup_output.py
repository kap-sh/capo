"""Generated from Smithy shape ``com.amazonaws.dynamodb#RestoreTableFromBackupOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.table_description


class RestoreTableFromBackupOutput(TypedDict, closed=True):
    table_description: NotRequired[
        "capo_dynamodb.types.table_description.TableDescription"
    ]
    """<p>The description of the table created from an existing backup.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RestoreTableFromBackupOutput:
    out: RestoreTableFromBackupOutput = {}  # type: ignore[typeddict-item]
    if data.get("TableDescription") is not None:
        import capo_dynamodb.types.table_description

        out["table_description"] = (
            capo_dynamodb.types.table_description._deserialize_aws_json_1_0(
                data["TableDescription"]
            )
        )
    return out
