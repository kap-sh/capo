"""Generated from Smithy shape ``com.amazonaws.route53#ListResourceRecordSetChangesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.change_history_sort_order
    import capo_route_53.types.change_history_time_bound
    import capo_route_53.types.dns_name
    import capo_route_53.types.pagination_token
    import capo_route_53.types.resource_id
    import capo_route_53.types.rr_type


class ListResourceRecordSetChangesRequest(TypedDict, closed=True):
    hosted_zone_id: "capo_route_53.types.resource_id.ResourceId"
    """<p>The ID of the hosted zone that you want to list changes for.</p>"""
    record_name: NotRequired["capo_route_53.types.dns_name.DNSName"]
    """<p>The name of the resource record sets that you want to list changes for, for example, <code>www.example.com</code>. The name must be the name of the hosted zone or a subdomain of it. If you specify <code>RecordName</code>, you must also specify <code>RecordType</code>. If you specify neither, the results include every change in the hosted zone.</p>"""
    record_type: NotRequired["capo_route_53.types.rr_type.RRType"]
    """<p>The DNS record type of the resource record sets that you want to list changes for. If you specify <code>RecordType</code>, you must also specify <code>RecordName</code>.</p>"""
    submitted_after: NotRequired[
        "capo_route_53.types.change_history_time_bound.ChangeHistoryTimeBound"
    ]
    """<p>The start of the time range, in ISO 8601 format with a UTC offset, for example <code>2026-12-01T00:00:00Z</code> or <code>2026-12-01T05:30:00.123+05:30</code>. You can specify up to nine fractional digits. Route 53 rounds a value with more than millisecond precision up to the next millisecond. The range includes <code>SubmittedAfter</code>.</p> <p>If you don't specify a value, the range starts at <code>RetentionStartsAt</code>. If you specify a value that's earlier than <code>RetentionStartsAt</code>, Route 53 returns an <code>InvalidInput</code> error that includes the earliest time that you can specify.</p> <p>Because submit times can be slightly out of order, a returned <code>SubmittedAt</code> can fall just outside the range that you requested.</p>"""
    submitted_before: NotRequired[
        "capo_route_53.types.change_history_time_bound.ChangeHistoryTimeBound"
    ]
    """<p>The end of the time range, in ISO 8601 format with a UTC offset, for example <code>2026-12-02T00:00:00Z</code> or <code>2026-12-02T05:30:00.123+05:30</code>. You can specify up to nine fractional digits. Route 53 rounds a value with more than millisecond precision up to the next millisecond. The range excludes <code>SubmittedBefore</code>. The value must be at least one millisecond later than <code>SubmittedAfter</code>, or later than <code>RetentionStartsAt</code> if you omit <code>SubmittedAfter</code>.</p> <p>If the range ends within a few seconds of the current time, a later request for the same range might return more changes.</p>"""
    sort_order: NotRequired[
        "capo_route_53.types.change_history_sort_order.ChangeHistorySortOrder"
    ]
    """<p>The order in which you want Route 53 to return changes. Valid values:</p> <ul> <li> <p> <code>DESCENDING</code> – Newest first. This is the default.</p> </li> <li> <p> <code>ASCENDING</code> – Oldest first.</p> </li> </ul>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of changes that you want Route 53 to return in this response. Specify a value from 1 to 100. If you don't specify a value, Route 53 returns up to 100 changes.</p>"""
    next_token: NotRequired["capo_route_53.types.pagination_token.PaginationToken"]
    """<p>If the response to a previous <code>ListResourceRecordSetChanges</code> request included a <code>NextToken</code> element, specify that value here to get the next page of results. If the previous request included any of the following parameters, include them with exactly the same values: <code>SubmittedAfter</code>, <code>SubmittedBefore</code>, <code>SortOrder</code>, <code>RecordName</code>, and <code>RecordType</code>. If you don't, Route 53 returns an <code>InvalidInput</code> error. If you don't specify <code>NextToken</code>, Route 53 returns the first page of results.</p> <p>A <code>NextToken</code> expires 24 hours after Route 53 returns it, and you can use it only with the hosted zone that it was returned for.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: ListResourceRecordSetChangesRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> ListResourceRecordSetChangesRequest:
    out: ListResourceRecordSetChangesRequest = {}  # type: ignore[typeddict-item]
    child_hosted_zone_id = el.find("HostedZoneId")
    if child_hosted_zone_id is not None:
        out["hosted_zone_id"] = str(child_hosted_zone_id.text or "")
    else:
        out["hosted_zone_id"] = ""
    child_record_name = el.find("RecordName")
    if child_record_name is not None:
        out["record_name"] = str(child_record_name.text or "")
    child_record_type = el.find("RecordType")
    if child_record_type is not None:
        import capo_route_53.types.rr_type

        out["record_type"] = capo_route_53.types.rr_type.deserialize_xml(
            child_record_type
        )
    child_submitted_after = el.find("SubmittedAfter")
    if child_submitted_after is not None:
        out["submitted_after"] = str(child_submitted_after.text or "")
    child_submitted_before = el.find("SubmittedBefore")
    if child_submitted_before is not None:
        out["submitted_before"] = str(child_submitted_before.text or "")
    child_sort_order = el.find("SortOrder")
    if child_sort_order is not None:
        import capo_route_53.types.change_history_sort_order

        out["sort_order"] = (
            capo_route_53.types.change_history_sort_order.deserialize_xml(
                child_sort_order
            )
        )
    child_max_results = el.find("MaxResults")
    if child_max_results is not None:
        out["max_results"] = int(child_max_results.text or "")
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
