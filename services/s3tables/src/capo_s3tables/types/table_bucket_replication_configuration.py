"""Generated from Smithy shape ``com.amazonaws.s3tables#TableBucketReplicationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.iam_role
    import capo_s3tables.types.table_bucket_replication_rules


class TableBucketReplicationConfiguration(TypedDict, closed=True):
    role: "capo_s3tables.types.iam_role.IAMRole"
    """<p>The Amazon Resource Name (ARN) of the IAM role that S3 Tables assumes to replicate tables on your behalf.</p>"""
    rules: (
        "capo_s3tables.types.table_bucket_replication_rules.TableBucketReplicationRules"
    )
    """<p>An array of replication rules that define which tables to replicate and where to replicate them.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TableBucketReplicationConfiguration) -> dict:
    out: dict = {}
    out["role"] = value["role"]
    import capo_s3tables.types.table_bucket_replication_rules

    out["rules"] = capo_s3tables.types.table_bucket_replication_rules._serialize_json(
        value["rules"]
    )
    return out


def _deserialize_json(data: dict) -> TableBucketReplicationConfiguration:
    out: TableBucketReplicationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("role") is not None:
        out["role"] = data["role"]
    else:
        out["role"] = ""
    if data.get("rules") is not None:
        import capo_s3tables.types.table_bucket_replication_rules

        out["rules"] = (
            capo_s3tables.types.table_bucket_replication_rules._deserialize_json(
                data["rules"]
            )
        )
    else:
        out["rules"] = []
    return out
