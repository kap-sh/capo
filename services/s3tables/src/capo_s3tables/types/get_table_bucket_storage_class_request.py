"""Generated from Smithy shape ``com.amazonaws.s3tables#GetTableBucketStorageClassRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.table_bucket_arn


class GetTableBucketStorageClassRequest(TypedDict, closed=True):
    table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN"
    """<p>The Amazon Resource Name (ARN) of the table bucket.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetTableBucketStorageClassRequest) -> dict:
    out: dict = {}
    return out
