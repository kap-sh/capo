"""Generated from Smithy shape ``com.amazonaws.route53#ListResourceRecordSetChangesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.pagination_token
    import capo_route_53.types.resource_record_set_changes


class ListResourceRecordSetChangesResponse(TypedDict, closed=True):
    resource_record_set_changes: (
        "capo_route_53.types.resource_record_set_changes.ResourceRecordSetChanges"
    )
    """<p>The changes on this page of results. The list is empty if there are no changes that match the request.</p>"""
    next_token: NotRequired["capo_route_53.types.pagination_token.PaginationToken"]
    """<p>If there might be more changes to list, a token that you can specify in the <code>NextToken</code> parameter of another request to get the next page of results. If there are no more changes to list, the response doesn't include <code>NextToken</code>.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: ListResourceRecordSetChangesResponse, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_route_53.types.resource_record_set_changes

    capo_route_53.types.resource_record_set_changes.serialize_xml(
        value["resource_record_set_changes"], el, "ResourceRecordSetChanges"
    )
    if "next_token" in value:
        SubElement(el, "NextToken").text = str(value["next_token"])


def deserialize_xml(el: Element) -> ListResourceRecordSetChangesResponse:
    out: ListResourceRecordSetChangesResponse = {}  # type: ignore[typeddict-item]
    child_resource_record_set_changes = el.find("ResourceRecordSetChanges")
    if child_resource_record_set_changes is not None:
        import capo_route_53.types.resource_record_set_changes

        out["resource_record_set_changes"] = (
            capo_route_53.types.resource_record_set_changes.deserialize_xml(
                child_resource_record_set_changes
            )
        )
    else:
        out["resource_record_set_changes"] = []
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
