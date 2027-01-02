"""Generated from Smithy shape ``com.amazonaws.s3#DestinationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.s3_tables_bucket_arn
    import capo_s3.types.s3_tables_bucket_type
    import capo_s3.types.s3_tables_namespace


class DestinationResult(TypedDict, closed=True):
    table_bucket_type: NotRequired[
        "capo_s3.types.s3_tables_bucket_type.S3TablesBucketType"
    ]
    """<p> The type of the table bucket where the metadata configuration is stored. The <code>aws</code> value indicates an Amazon Web Services managed table bucket, and the <code>customer</code> value indicates a customer-managed table bucket. V2 metadata configurations are stored in Amazon Web Services managed table buckets, and V1 metadata configurations are stored in customer-managed table buckets. </p>"""
    table_bucket_arn: NotRequired[
        "capo_s3.types.s3_tables_bucket_arn.S3TablesBucketArn"
    ]
    """<p> The Amazon Resource Name (ARN) of the table bucket where the metadata configuration is stored. </p>"""
    table_namespace: NotRequired["capo_s3.types.s3_tables_namespace.S3TablesNamespace"]
    """<p> The namespace in the table bucket where the metadata tables for a metadata configuration are stored. </p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DestinationResult:
    out: DestinationResult = {}  # type: ignore[typeddict-item]
    child_table_bucket_type = el.find("TableBucketType")
    if child_table_bucket_type is not None:
        import capo_s3.types.s3_tables_bucket_type

        out["table_bucket_type"] = capo_s3.types.s3_tables_bucket_type._deserialize_xml(
            child_table_bucket_type
        )
    child_table_bucket_arn = el.find("TableBucketArn")
    if child_table_bucket_arn is not None:
        out["table_bucket_arn"] = str(child_table_bucket_arn.text or "")
    child_table_namespace = el.find("TableNamespace")
    if child_table_namespace is not None:
        out["table_namespace"] = str(child_table_namespace.text or "")
    return out
