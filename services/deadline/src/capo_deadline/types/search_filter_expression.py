"""Generated from Smithy shape ``com.amazonaws.deadline#SearchFilterExpression``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_deadline.errors import SerializationError
from capo_deadline.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_deadline.types.date_time_filter_expression
    import capo_deadline.types.parameter_filter_expression
    import capo_deadline.types.search_grouped_filter_expressions
    import capo_deadline.types.search_term_filter_expression
    import capo_deadline.types.string_filter_expression
    import capo_deadline.types.string_list_filter_expression


class SearchFilterExpressionDateTimeFilterMember(TypedDict, closed=True):
    dateTimeFilter: (
        "capo_deadline.types.date_time_filter_expression.DateTimeFilterExpression"
    )


class SearchFilterExpressionParameterFilterMember(TypedDict, closed=True):
    parameterFilter: (
        "capo_deadline.types.parameter_filter_expression.ParameterFilterExpression"
    )


class SearchFilterExpressionSearchTermFilterMember(TypedDict, closed=True):
    searchTermFilter: (
        "capo_deadline.types.search_term_filter_expression.SearchTermFilterExpression"
    )


class SearchFilterExpressionStringFilterMember(TypedDict, closed=True):
    stringFilter: "capo_deadline.types.string_filter_expression.StringFilterExpression"


class SearchFilterExpressionStringListFilterMember(TypedDict, closed=True):
    stringListFilter: (
        "capo_deadline.types.string_list_filter_expression.StringListFilterExpression"
    )


class SearchFilterExpressionGroupFilterMember(TypedDict, closed=True):
    groupFilter: "capo_deadline.types.search_grouped_filter_expressions.SearchGroupedFilterExpressions"


SearchFilterExpression: TypeAlias = (
    SearchFilterExpressionDateTimeFilterMember
    | SearchFilterExpressionParameterFilterMember
    | SearchFilterExpressionSearchTermFilterMember
    | SearchFilterExpressionStringFilterMember
    | SearchFilterExpressionStringListFilterMember
    | SearchFilterExpressionGroupFilterMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: SearchFilterExpression) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SearchFilterExpression: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "dateTimeFilter" in value:
        import capo_deadline.types.date_time_filter_expression

        return {
            "dateTimeFilter": capo_deadline.types.date_time_filter_expression._serialize_json(
                value["dateTimeFilter"]
            )
        }
    elif "parameterFilter" in value:
        import capo_deadline.types.parameter_filter_expression

        return {
            "parameterFilter": capo_deadline.types.parameter_filter_expression._serialize_json(
                value["parameterFilter"]
            )
        }
    elif "searchTermFilter" in value:
        import capo_deadline.types.search_term_filter_expression

        return {
            "searchTermFilter": capo_deadline.types.search_term_filter_expression._serialize_json(
                value["searchTermFilter"]
            )
        }
    elif "stringFilter" in value:
        import capo_deadline.types.string_filter_expression

        return {
            "stringFilter": capo_deadline.types.string_filter_expression._serialize_json(
                value["stringFilter"]
            )
        }
    elif "stringListFilter" in value:
        import capo_deadline.types.string_list_filter_expression

        return {
            "stringListFilter": capo_deadline.types.string_list_filter_expression._serialize_json(
                value["stringListFilter"]
            )
        }
    elif "groupFilter" in value:
        import capo_deadline.types.search_grouped_filter_expressions

        return {
            "groupFilter": capo_deadline.types.search_grouped_filter_expressions._serialize_json(
                value["groupFilter"]
            )
        }
    else:
        raise SerializationError("SearchFilterExpression: no variant present")
