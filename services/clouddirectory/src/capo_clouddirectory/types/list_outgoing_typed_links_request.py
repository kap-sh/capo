"""Generated from Smithy shape ``com.amazonaws.clouddirectory#ListOutgoingTypedLinksRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_clouddirectory.types.arn
    import capo_clouddirectory.types.consistency_level
    import capo_clouddirectory.types.next_token
    import capo_clouddirectory.types.number_results
    import capo_clouddirectory.types.object_reference
    import capo_clouddirectory.types.typed_link_attribute_range_list
    import capo_clouddirectory.types.typed_link_schema_and_facet_name


class ListOutgoingTypedLinksRequest(TypedDict, closed=True):
    directory_arn: "capo_clouddirectory.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the directory where you want to list the typed links.</p>"""
    object_reference: "capo_clouddirectory.types.object_reference.ObjectReference"
    """<p>A reference that identifies the object whose attributes will be listed.</p>"""
    filter_attribute_ranges: NotRequired[
        "capo_clouddirectory.types.typed_link_attribute_range_list.TypedLinkAttributeRangeList"
    ]
    """<p>Provides range filters for multiple attributes. When providing ranges to typed link selection, any inexact ranges must be specified at the end. Any attributes that do not have a range specified are presumed to match the entire range.</p>"""
    filter_typed_link: NotRequired[
        "capo_clouddirectory.types.typed_link_schema_and_facet_name.TypedLinkSchemaAndFacetName"
    ]
    """<p>Filters are interpreted in the order of the attributes defined on the typed link facet, not the order they are supplied to any API calls.</p>"""
    next_token: NotRequired["capo_clouddirectory.types.next_token.NextToken"]
    """<p>The pagination token.</p>"""
    max_results: NotRequired["capo_clouddirectory.types.number_results.NumberResults"]
    """<p>The maximum number of results to retrieve.</p>"""
    consistency_level: NotRequired[
        "capo_clouddirectory.types.consistency_level.ConsistencyLevel"
    ]
    """<p>The consistency level to execute the request at.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListOutgoingTypedLinksRequest) -> dict:
    out: dict = {}
    import capo_clouddirectory.types.object_reference

    out["ObjectReference"] = capo_clouddirectory.types.object_reference._serialize_json(
        value["object_reference"]
    )
    if "filter_attribute_ranges" in value:
        import capo_clouddirectory.types.typed_link_attribute_range_list

        out["FilterAttributeRanges"] = (
            capo_clouddirectory.types.typed_link_attribute_range_list._serialize_json(
                value["filter_attribute_ranges"]
            )
        )
    if "filter_typed_link" in value:
        import capo_clouddirectory.types.typed_link_schema_and_facet_name

        out["FilterTypedLink"] = (
            capo_clouddirectory.types.typed_link_schema_and_facet_name._serialize_json(
                value["filter_typed_link"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "consistency_level" in value:
        import capo_clouddirectory.types.consistency_level

        out["ConsistencyLevel"] = (
            capo_clouddirectory.types.consistency_level._serialize_json(
                value["consistency_level"]
            )
        )
    return out
