"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#Filter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.filter
    import capo_partnercentral_selling.types.filter_condition
    import capo_partnercentral_selling.types.filter_list


class Filter(TypedDict, closed=True):
    and_all_filters: NotRequired[
        "capo_partnercentral_selling.types.filter_list.FilterList"
    ]
    """<p>A list of child filters joined with a logical AND. The node matches only when every child filter matches.</p>"""
    or_all_filters: NotRequired[
        "capo_partnercentral_selling.types.filter_list.FilterList"
    ]
    """<p>A list of child filters joined with a logical OR. The node matches when at least one child filter matches.</p>"""
    not_filter: NotRequired["capo_partnercentral_selling.types.filter.Filter"]
    """<p>A single child filter that is negated. The node matches when the child filter doesn't match.</p>"""
    equals_to: NotRequired[
        "capo_partnercentral_selling.types.filter_condition.FilterCondition"
    ]
    """<p>A condition that matches when the field equals the supplied <code>StringValue</code>.</p>"""
    contains_any: NotRequired[
        "capo_partnercentral_selling.types.filter_condition.FilterCondition"
    ]
    """<p>A condition that matches when the field matches any of the values in the supplied <code>StringListValue</code>.</p>"""
    contains_all: NotRequired[
        "capo_partnercentral_selling.types.filter_condition.FilterCondition"
    ]
    """<p>A condition that matches when the field contains every value in the supplied <code>StringListValue</code>. Supported on fields that hold more than one value.</p>"""
    greater_than: NotRequired[
        "capo_partnercentral_selling.types.filter_condition.FilterCondition"
    ]
    """<p>A condition that matches when the date field is later than the supplied <code>DateValue</code>.</p>"""
    greater_than_or_equals: NotRequired[
        "capo_partnercentral_selling.types.filter_condition.FilterCondition"
    ]
    """<p>A condition that matches when the date field is the same as or later than the supplied <code>DateValue</code>.</p>"""
    less_than: NotRequired[
        "capo_partnercentral_selling.types.filter_condition.FilterCondition"
    ]
    """<p>A condition that matches when the date field is earlier than the supplied <code>DateValue</code>.</p>"""
    less_than_or_equals: NotRequired[
        "capo_partnercentral_selling.types.filter_condition.FilterCondition"
    ]
    """<p>A condition that matches when the date field is the same as or earlier than the supplied <code>DateValue</code>.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: Filter) -> dict:
    out: dict = {}
    if "and_all_filters" in value:
        import capo_partnercentral_selling.types.filter_list

        out["AndAllFilters"] = (
            capo_partnercentral_selling.types.filter_list.serialize_aws_json_1_0(
                value["and_all_filters"]
            )
        )
    if "or_all_filters" in value:
        import capo_partnercentral_selling.types.filter_list

        out["OrAllFilters"] = (
            capo_partnercentral_selling.types.filter_list.serialize_aws_json_1_0(
                value["or_all_filters"]
            )
        )
    if "not_filter" in value:
        import capo_partnercentral_selling.types.filter

        out["NotFilter"] = (
            capo_partnercentral_selling.types.filter.serialize_aws_json_1_0(
                value["not_filter"]
            )
        )
    if "equals_to" in value:
        import capo_partnercentral_selling.types.filter_condition

        out["EqualsTo"] = (
            capo_partnercentral_selling.types.filter_condition.serialize_aws_json_1_0(
                value["equals_to"]
            )
        )
    if "contains_any" in value:
        import capo_partnercentral_selling.types.filter_condition

        out["ContainsAny"] = (
            capo_partnercentral_selling.types.filter_condition.serialize_aws_json_1_0(
                value["contains_any"]
            )
        )
    if "contains_all" in value:
        import capo_partnercentral_selling.types.filter_condition

        out["ContainsAll"] = (
            capo_partnercentral_selling.types.filter_condition.serialize_aws_json_1_0(
                value["contains_all"]
            )
        )
    if "greater_than" in value:
        import capo_partnercentral_selling.types.filter_condition

        out["GreaterThan"] = (
            capo_partnercentral_selling.types.filter_condition.serialize_aws_json_1_0(
                value["greater_than"]
            )
        )
    if "greater_than_or_equals" in value:
        import capo_partnercentral_selling.types.filter_condition

        out["GreaterThanOrEquals"] = (
            capo_partnercentral_selling.types.filter_condition.serialize_aws_json_1_0(
                value["greater_than_or_equals"]
            )
        )
    if "less_than" in value:
        import capo_partnercentral_selling.types.filter_condition

        out["LessThan"] = (
            capo_partnercentral_selling.types.filter_condition.serialize_aws_json_1_0(
                value["less_than"]
            )
        )
    if "less_than_or_equals" in value:
        import capo_partnercentral_selling.types.filter_condition

        out["LessThanOrEquals"] = (
            capo_partnercentral_selling.types.filter_condition.serialize_aws_json_1_0(
                value["less_than_or_equals"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> Filter:
    out: Filter = {}  # type: ignore[typeddict-item]
    if data.get("AndAllFilters") is not None:
        import capo_partnercentral_selling.types.filter_list

        out["and_all_filters"] = (
            capo_partnercentral_selling.types.filter_list.deserialize_aws_json_1_0(
                data["AndAllFilters"]
            )
        )
    if data.get("OrAllFilters") is not None:
        import capo_partnercentral_selling.types.filter_list

        out["or_all_filters"] = (
            capo_partnercentral_selling.types.filter_list.deserialize_aws_json_1_0(
                data["OrAllFilters"]
            )
        )
    if data.get("NotFilter") is not None:
        import capo_partnercentral_selling.types.filter

        out["not_filter"] = (
            capo_partnercentral_selling.types.filter.deserialize_aws_json_1_0(
                data["NotFilter"]
            )
        )
    if data.get("EqualsTo") is not None:
        import capo_partnercentral_selling.types.filter_condition

        out["equals_to"] = (
            capo_partnercentral_selling.types.filter_condition.deserialize_aws_json_1_0(
                data["EqualsTo"]
            )
        )
    if data.get("ContainsAny") is not None:
        import capo_partnercentral_selling.types.filter_condition

        out["contains_any"] = (
            capo_partnercentral_selling.types.filter_condition.deserialize_aws_json_1_0(
                data["ContainsAny"]
            )
        )
    if data.get("ContainsAll") is not None:
        import capo_partnercentral_selling.types.filter_condition

        out["contains_all"] = (
            capo_partnercentral_selling.types.filter_condition.deserialize_aws_json_1_0(
                data["ContainsAll"]
            )
        )
    if data.get("GreaterThan") is not None:
        import capo_partnercentral_selling.types.filter_condition

        out["greater_than"] = (
            capo_partnercentral_selling.types.filter_condition.deserialize_aws_json_1_0(
                data["GreaterThan"]
            )
        )
    if data.get("GreaterThanOrEquals") is not None:
        import capo_partnercentral_selling.types.filter_condition

        out["greater_than_or_equals"] = (
            capo_partnercentral_selling.types.filter_condition.deserialize_aws_json_1_0(
                data["GreaterThanOrEquals"]
            )
        )
    if data.get("LessThan") is not None:
        import capo_partnercentral_selling.types.filter_condition

        out["less_than"] = (
            capo_partnercentral_selling.types.filter_condition.deserialize_aws_json_1_0(
                data["LessThan"]
            )
        )
    if data.get("LessThanOrEquals") is not None:
        import capo_partnercentral_selling.types.filter_condition

        out["less_than_or_equals"] = (
            capo_partnercentral_selling.types.filter_condition.deserialize_aws_json_1_0(
                data["LessThanOrEquals"]
            )
        )
    return out
