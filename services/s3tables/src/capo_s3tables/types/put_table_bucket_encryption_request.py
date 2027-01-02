"""Generated from Smithy shape ``com.amazonaws.s3tables#PutTableBucketEncryptionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.encryption_configuration
    import capo_s3tables.types.table_bucket_arn


class PutTableBucketEncryptionRequest(TypedDict, closed=True):
    table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN"
    """<p>The Amazon Resource Name (ARN) of the table bucket.</p>"""
    encryption_configuration: (
        "capo_s3tables.types.encryption_configuration.EncryptionConfiguration"
    )
    """<p>The encryption configuration to apply to the table bucket.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutTableBucketEncryptionRequest) -> dict:
    out: dict = {}
    import capo_s3tables.types.encryption_configuration

    out["encryptionConfiguration"] = (
        capo_s3tables.types.encryption_configuration._serialize_json(
            value["encryption_configuration"]
        )
    )
    return out
