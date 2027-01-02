"""Generated from Smithy shape ``com.amazonaws.customerprofiles#CreateSegmentDefinitionRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.segment_group
    import capo_customer_profiles.types.segment_sort
    import capo_customer_profiles.types.sensitive_string1_to4000
    import capo_customer_profiles.types.sensitive_string1_to50000
    import capo_customer_profiles.types.string1_to255
    import capo_customer_profiles.types.tag_map


class CreateSegmentDefinitionRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    segment_definition_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the segment definition.</p>"""
    display_name: "capo_customer_profiles.types.string1_to255.string1To255"
    """<p>The display name of the segment definition.</p>"""
    description: NotRequired[
        "capo_customer_profiles.types.sensitive_string1_to4000.sensitiveString1To4000"
    ]
    """<p>The description of the segment definition.</p>"""
    segment_groups: NotRequired[
        "capo_customer_profiles.types.segment_group.SegmentGroup"
    ]
    """<p>Specifies the base segments and dimensions for a segment definition along with their respective relationship.</p>"""
    segment_sql_query: NotRequired[
        "capo_customer_profiles.types.sensitive_string1_to50000.sensitiveString1To50000"
    ]
    """<p>The segment SQL query.</p>"""
    segment_sort: NotRequired["capo_customer_profiles.types.segment_sort.SegmentSort"]
    """<p>The segment sort.</p>"""
    tags: NotRequired["capo_customer_profiles.types.tag_map.TagMap"]
    """<p>The tags used to organize, track, or control access for this resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateSegmentDefinitionRequest) -> dict:
    out: dict = {}
    out["DisplayName"] = value["display_name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "segment_groups" in value:
        import capo_customer_profiles.types.segment_group

        out["SegmentGroups"] = (
            capo_customer_profiles.types.segment_group._serialize_json(
                value["segment_groups"]
            )
        )
    if "segment_sql_query" in value:
        out["SegmentSqlQuery"] = value["segment_sql_query"]
    if "segment_sort" in value:
        import capo_customer_profiles.types.segment_sort

        out["SegmentSort"] = capo_customer_profiles.types.segment_sort._serialize_json(
            value["segment_sort"]
        )
    if "tags" in value:
        import capo_customer_profiles.types.tag_map

        out["Tags"] = capo_customer_profiles.types.tag_map._serialize_json(
            value["tags"]
        )
    return out


def _redact_sensitive(value: CreateSegmentDefinitionRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "segment_groups" in value:
        out["segment_groups"] = "*** Sensitive Data Redacted ***"
    if "segment_sql_query" in value:
        out["segment_sql_query"] = "*** Sensitive Data Redacted ***"
    if "segment_sort" in value:
        out["segment_sort"] = "*** Sensitive Data Redacted ***"
    return out
