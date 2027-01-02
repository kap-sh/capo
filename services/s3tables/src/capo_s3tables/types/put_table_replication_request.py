"""Generated from Smithy shape ``com.amazonaws.s3tables#PutTableReplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.table_arn
    import capo_s3tables.types.table_replication_configuration


class PutTableReplicationRequest(TypedDict, closed=True):
    table_arn: "capo_s3tables.types.table_arn.TableARN"
    """<p>The Amazon Resource Name (ARN) of the source table.</p>"""
    version_token: NotRequired["str"]
    """<p>A version token from a previous GetTableReplication call. Use this token to ensure you're updating the expected version of the configuration.</p>"""
    configuration: "capo_s3tables.types.table_replication_configuration.TableReplicationConfiguration"
    """<p>The replication configuration to apply to the table, including the IAM role and replication rules.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutTableReplicationRequest) -> dict:
    out: dict = {}
    import capo_s3tables.types.table_replication_configuration

    out["configuration"] = (
        capo_s3tables.types.table_replication_configuration._serialize_json(
            value["configuration"]
        )
    )
    return out
