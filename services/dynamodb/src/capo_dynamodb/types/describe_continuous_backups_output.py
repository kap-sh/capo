"""Generated from Smithy shape ``com.amazonaws.dynamodb#DescribeContinuousBackupsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.continuous_backups_description


class DescribeContinuousBackupsOutput(TypedDict, closed=True):
    continuous_backups_description: NotRequired[
        "capo_dynamodb.types.continuous_backups_description.ContinuousBackupsDescription"
    ]
    """<p>Represents the continuous backups and point in time recovery settings on the table.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeContinuousBackupsOutput:
    out: DescribeContinuousBackupsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ContinuousBackupsDescription") is not None:
        import capo_dynamodb.types.continuous_backups_description

        out["continuous_backups_description"] = (
            capo_dynamodb.types.continuous_backups_description._deserialize_aws_json_1_0(
                data["ContinuousBackupsDescription"]
            )
        )
    return out
