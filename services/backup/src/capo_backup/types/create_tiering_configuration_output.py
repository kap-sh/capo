"""Generated from Smithy shape ``com.amazonaws.backup#CreateTieringConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.arn
    import capo_backup.types.string
    import capo_backup.types.timestamp


class CreateTieringConfigurationOutput(TypedDict, closed=True):
    tiering_configuration_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>An Amazon Resource Name (ARN) that uniquely identifies the created tiering configuration.</p>"""
    tiering_configuration_name: NotRequired["capo_backup.types.string.string"]
    """<p>This unique string is the name of the tiering configuration.</p> <p>The name cannot be changed after creation. The name consists of only alphanumeric characters and underscores. Maximum length is 200.</p>"""
    creation_time: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time a tiering configuration was created, in Unix format and Coordinated Universal Time (UTC). The value of <code>CreationTime</code> is accurate to milliseconds. For example, the value 1516925490.087 represents Friday, January 26, 2018 12:11:30.087AM.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTieringConfigurationOutput:
    out: CreateTieringConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("TieringConfigurationArn") is not None:
        out["tiering_configuration_arn"] = data["TieringConfigurationArn"]
    if data.get("TieringConfigurationName") is not None:
        out["tiering_configuration_name"] = data["TieringConfigurationName"]
    if data.get("CreationTime") is not None:
        import capo_backup.types.timestamp

        out["creation_time"] = capo_backup.types.timestamp._deserialize_json(
            data["CreationTime"]
        )
    return out
