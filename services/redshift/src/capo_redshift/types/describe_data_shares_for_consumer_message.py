"""Generated from Smithy shape ``com.amazonaws.redshift#DescribeDataSharesForConsumerMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.data_share_status_for_consumer
    import capo_redshift.types.integer_optional
    import capo_redshift.types.string


class DescribeDataSharesForConsumerMessage(TypedDict, closed=True):
    consumer_arn: NotRequired["capo_redshift.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the consumer namespace that returns in the list of datashares.</p>"""
    status: NotRequired[
        "capo_redshift.types.data_share_status_for_consumer.DataShareStatusForConsumer"
    ]
    """<p>An identifier giving the status of a datashare in the consumer cluster. If this field is specified, Amazon Redshift returns the list of datashares that have the specified status.</p>"""
    max_records: NotRequired["capo_redshift.types.integer_optional.IntegerOptional"]
    """<p>The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified <code>MaxRecords</code> value, a value is returned in a <code>marker</code> field of the response. You can retrieve the next set of records by retrying the command with the returned marker value. </p>"""
    marker: NotRequired["capo_redshift.types.string.String"]
    """<p>An optional parameter that specifies the starting point to return a set of response records. When the results of a <a>DescribeDataSharesForConsumer</a> request exceed the value specified in <code>MaxRecords</code>, Amazon Web Services returns a value in the <code>Marker</code> field of the response. You can retrieve the next set of response records by providing the returned marker value in the <code>Marker</code> parameter and retrying the request. </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeDataSharesForConsumerMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "consumer_arn" in value:
        pairs.append((f"{key_prefix}ConsumerArn", str(value["consumer_arn"])))
    if "status" in value:
        import capo_redshift.types.data_share_status_for_consumer

        capo_redshift.types.data_share_status_for_consumer._serialize_query(
            value["status"], pairs, f"{key_prefix}Status"
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
