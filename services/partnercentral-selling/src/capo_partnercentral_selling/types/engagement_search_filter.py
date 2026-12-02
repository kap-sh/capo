"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementSearchFilter``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.engagement_search_filter
    import capo_partnercentral_selling.types.engagement_search_filter_list
    import capo_partnercentral_selling.types.engagement_search_predicate


class EngagementSearchFilter(TypedDict, closed=True):
    and_all_filters: NotRequired[
        "capo_partnercentral_selling.types.engagement_search_filter_list.EngagementSearchFilterList"
    ]
    """<p>A list of sub-filters that are joined with a logical AND. The node matches only when every sub-filter matches.</p>"""
    or_all_filters: NotRequired[
        "capo_partnercentral_selling.types.engagement_search_filter_list.EngagementSearchFilterList"
    ]
    """<p>A list of sub-filters that are joined with a logical OR. The node matches when at least one sub-filter matches.</p>"""
    not_filter: NotRequired[
        "capo_partnercentral_selling.types.engagement_search_filter.EngagementSearchFilter"
    ]
    """<p>A single sub-filter that is negated. The node matches when the sub-filter does not match.</p>"""
    equals_to: NotRequired[
        "capo_partnercentral_selling.types.engagement_search_predicate.EngagementSearchPredicate"
    ]
    """<p>A leaf condition that matches when the field equals the supplied <code>StringValue</code>.</p>"""
    contains_any: NotRequired[
        "capo_partnercentral_selling.types.engagement_search_predicate.EngagementSearchPredicate"
    ]
    """<p>A leaf condition that matches when the field contains any of the supplied values as a case-insensitive substring. Specify a single <code>StringValue</code> or a <code>StringListValue</code>. For a field that holds one value for each lead interaction, the condition matches when any of those values contains a supplied value. Supported on string fields only.</p>"""
    contains_all: NotRequired[
        "capo_partnercentral_selling.types.engagement_search_predicate.EngagementSearchPredicate"
    ]
    """<p>A leaf condition that matches when the field holds every supplied value exactly. Specify a single <code>StringValue</code> or a <code>StringListValue</code>. For a field that holds one value for each lead interaction, each supplied value must be present on at least one interaction. For a single-valued field, a list of more than one value returns no results. Supported on string fields only.</p>"""
    greater_than: NotRequired[
        "capo_partnercentral_selling.types.engagement_search_predicate.EngagementSearchPredicate"
    ]
    """<p>A leaf condition that matches when the field is greater than the supplied value. This condition is supported only on ordered fields, such as date and numeric fields.</p>"""
    greater_than_or_equals: NotRequired[
        "capo_partnercentral_selling.types.engagement_search_predicate.EngagementSearchPredicate"
    ]
    """<p>A leaf condition that matches when the field is greater than or equal to the supplied value. This condition is supported only on ordered fields, such as date and numeric fields.</p>"""
    less_than: NotRequired[
        "capo_partnercentral_selling.types.engagement_search_predicate.EngagementSearchPredicate"
    ]
    """<p>A leaf condition that matches when the field is less than the supplied value. This condition is supported only on ordered fields, such as date and numeric fields.</p>"""
    less_than_or_equals: NotRequired[
        "capo_partnercentral_selling.types.engagement_search_predicate.EngagementSearchPredicate"
    ]
    """<p>A leaf condition that matches when the field is less than or equal to the supplied value. This condition is supported only on ordered fields, such as date and numeric fields.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: EngagementSearchFilter) -> dict:
    out: dict = {}
    if "and_all_filters" in value:
        import capo_partnercentral_selling.types.engagement_search_filter_list

        out["AndAllFilters"] = (
            capo_partnercentral_selling.types.engagement_search_filter_list.serialize_aws_json_1_0(
                value["and_all_filters"]
            )
        )
    if "or_all_filters" in value:
        import capo_partnercentral_selling.types.engagement_search_filter_list

        out["OrAllFilters"] = (
            capo_partnercentral_selling.types.engagement_search_filter_list.serialize_aws_json_1_0(
                value["or_all_filters"]
            )
        )
    if "not_filter" in value:
        import capo_partnercentral_selling.types.engagement_search_filter

        out["NotFilter"] = (
            capo_partnercentral_selling.types.engagement_search_filter.serialize_aws_json_1_0(
                value["not_filter"]
            )
        )
    if "equals_to" in value:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["EqualsTo"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.serialize_aws_json_1_0(
                value["equals_to"]
            )
        )
    if "contains_any" in value:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["ContainsAny"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.serialize_aws_json_1_0(
                value["contains_any"]
            )
        )
    if "contains_all" in value:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["ContainsAll"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.serialize_aws_json_1_0(
                value["contains_all"]
            )
        )
    if "greater_than" in value:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["GreaterThan"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.serialize_aws_json_1_0(
                value["greater_than"]
            )
        )
    if "greater_than_or_equals" in value:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["GreaterThanOrEquals"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.serialize_aws_json_1_0(
                value["greater_than_or_equals"]
            )
        )
    if "less_than" in value:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["LessThan"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.serialize_aws_json_1_0(
                value["less_than"]
            )
        )
    if "less_than_or_equals" in value:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["LessThanOrEquals"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.serialize_aws_json_1_0(
                value["less_than_or_equals"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> EngagementSearchFilter:
    out: EngagementSearchFilter = {}  # type: ignore[typeddict-item]
    if data.get("AndAllFilters") is not None:
        import capo_partnercentral_selling.types.engagement_search_filter_list

        out["and_all_filters"] = (
            capo_partnercentral_selling.types.engagement_search_filter_list.deserialize_aws_json_1_0(
                data["AndAllFilters"]
            )
        )
    if data.get("OrAllFilters") is not None:
        import capo_partnercentral_selling.types.engagement_search_filter_list

        out["or_all_filters"] = (
            capo_partnercentral_selling.types.engagement_search_filter_list.deserialize_aws_json_1_0(
                data["OrAllFilters"]
            )
        )
    if data.get("NotFilter") is not None:
        import capo_partnercentral_selling.types.engagement_search_filter

        out["not_filter"] = (
            capo_partnercentral_selling.types.engagement_search_filter.deserialize_aws_json_1_0(
                data["NotFilter"]
            )
        )
    if data.get("EqualsTo") is not None:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["equals_to"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.deserialize_aws_json_1_0(
                data["EqualsTo"]
            )
        )
    if data.get("ContainsAny") is not None:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["contains_any"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.deserialize_aws_json_1_0(
                data["ContainsAny"]
            )
        )
    if data.get("ContainsAll") is not None:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["contains_all"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.deserialize_aws_json_1_0(
                data["ContainsAll"]
            )
        )
    if data.get("GreaterThan") is not None:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["greater_than"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.deserialize_aws_json_1_0(
                data["GreaterThan"]
            )
        )
    if data.get("GreaterThanOrEquals") is not None:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["greater_than_or_equals"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.deserialize_aws_json_1_0(
                data["GreaterThanOrEquals"]
            )
        )
    if data.get("LessThan") is not None:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["less_than"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.deserialize_aws_json_1_0(
                data["LessThan"]
            )
        )
    if data.get("LessThanOrEquals") is not None:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["less_than_or_equals"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.deserialize_aws_json_1_0(
                data["LessThanOrEquals"]
            )
        )
    return out


def redact_sensitive(value: EngagementSearchFilter) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "and_all_filters" in value:
        import capo_partnercentral_selling.types.engagement_search_filter_list

        out["and_all_filters"] = (
            capo_partnercentral_selling.types.engagement_search_filter_list.redact_sensitive(
                value["and_all_filters"]
            )
        )
    if "or_all_filters" in value:
        import capo_partnercentral_selling.types.engagement_search_filter_list

        out["or_all_filters"] = (
            capo_partnercentral_selling.types.engagement_search_filter_list.redact_sensitive(
                value["or_all_filters"]
            )
        )
    if "not_filter" in value:
        import capo_partnercentral_selling.types.engagement_search_filter

        out["not_filter"] = (
            capo_partnercentral_selling.types.engagement_search_filter.redact_sensitive(
                value["not_filter"]
            )
        )
    if "equals_to" in value:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["equals_to"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.redact_sensitive(
                value["equals_to"]
            )
        )
    if "contains_any" in value:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["contains_any"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.redact_sensitive(
                value["contains_any"]
            )
        )
    if "contains_all" in value:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["contains_all"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.redact_sensitive(
                value["contains_all"]
            )
        )
    if "greater_than" in value:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["greater_than"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.redact_sensitive(
                value["greater_than"]
            )
        )
    if "greater_than_or_equals" in value:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["greater_than_or_equals"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.redact_sensitive(
                value["greater_than_or_equals"]
            )
        )
    if "less_than" in value:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["less_than"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.redact_sensitive(
                value["less_than"]
            )
        )
    if "less_than_or_equals" in value:
        import capo_partnercentral_selling.types.engagement_search_predicate

        out["less_than_or_equals"] = (
            capo_partnercentral_selling.types.engagement_search_predicate.redact_sensitive(
                value["less_than_or_equals"]
            )
        )
    return out
