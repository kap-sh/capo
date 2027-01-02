"""Generated from Smithy shape ``com.amazonaws.redshift#DataShareAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.boolean_optional
    import capo_redshift.types.data_share_status
    import capo_redshift.types.string
    import capo_redshift.types.t_stamp


class DataShareAssociation(TypedDict, closed=True):
    consumer_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the consumer accounts that have an association with a producer datashare.</p>"""
    status: NotRequired["capo_redshift.types.data_share_status.DataShareStatus"]
    """<p>The status of the datashare that is associated.</p>"""
    consumer_region: NotRequired["capo_redshift.types.string.String"]
    """<p>The Amazon Web Services Region of the consumer accounts that have an association with a producer datashare.</p>"""
    created_date: NotRequired["capo_redshift.types.t_stamp.TStamp"]
    """<p>The creation date of the datashare that is associated.</p>"""
    status_change_date: NotRequired["capo_redshift.types.t_stamp.TStamp"]
    """<p>The status change data of the datashare that is associated.</p>"""
    producer_allowed_writes: NotRequired[
        "capo_redshift.types.boolean_optional.BooleanOptional"
    ]
    """<p>Specifies whether write operations were allowed during data share authorization.</p>"""
    consumer_accepted_writes: NotRequired[
        "capo_redshift.types.boolean_optional.BooleanOptional"
    ]
    """<p>Specifies whether write operations were allowed during data share association.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DataShareAssociation:
    out: DataShareAssociation = {}  # type: ignore[typeddict-item]
    child_consumer_identifier = el.find("ConsumerIdentifier")
    if child_consumer_identifier is not None:
        out["consumer_identifier"] = str(child_consumer_identifier.text or "")
    child_status = el.find("Status")
    if child_status is not None:
        import capo_redshift.types.data_share_status

        out["status"] = capo_redshift.types.data_share_status._deserialize_query(
            child_status
        )
    child_consumer_region = el.find("ConsumerRegion")
    if child_consumer_region is not None:
        out["consumer_region"] = str(child_consumer_region.text or "")
    child_created_date = el.find("CreatedDate")
    if child_created_date is not None:
        import capo_redshift.types.t_stamp

        out["created_date"] = capo_redshift.types.t_stamp._deserialize_query(
            child_created_date
        )
    child_status_change_date = el.find("StatusChangeDate")
    if child_status_change_date is not None:
        import capo_redshift.types.t_stamp

        out["status_change_date"] = capo_redshift.types.t_stamp._deserialize_query(
            child_status_change_date
        )
    child_producer_allowed_writes = el.find("ProducerAllowedWrites")
    if child_producer_allowed_writes is not None:
        out["producer_allowed_writes"] = (
            child_producer_allowed_writes.text or ""
        ).lower() == "true"
    child_consumer_accepted_writes = el.find("ConsumerAcceptedWrites")
    if child_consumer_accepted_writes is not None:
        out["consumer_accepted_writes"] = (
            child_consumer_accepted_writes.text or ""
        ).lower() == "true"
    return out
