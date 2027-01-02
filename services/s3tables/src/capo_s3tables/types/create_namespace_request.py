"""Generated from Smithy shape ``com.amazonaws.s3tables#CreateNamespaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.namespace_list
    import capo_s3tables.types.table_bucket_arn


class CreateNamespaceRequest(TypedDict, closed=True):
    table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN"
    """<p>The Amazon Resource Name (ARN) of the table bucket to create the namespace in.</p>"""
    namespace: "capo_s3tables.types.namespace_list.NamespaceList"
    """<p>A name for the namespace.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateNamespaceRequest) -> dict:
    out: dict = {}
    import capo_s3tables.types.namespace_list

    out["namespace"] = capo_s3tables.types.namespace_list._serialize_json(
        value["namespace"]
    )
    return out
