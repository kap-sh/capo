"""Generated from Smithy shape ``com.amazonaws.connectcases#CaseFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connectcases.errors import SerializationError
from capo_connectcases.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connectcases.types.case_filter
    import capo_connectcases.types.case_filter_list
    import capo_connectcases.types.field_filter
    import capo_connectcases.types.tag_filter


class CaseFilterFieldMember(TypedDict, closed=True):
    field: "capo_connectcases.types.field_filter.FieldFilter"


CaseFilterNotMember = TypedDict(
    "CaseFilterNotMember",
    {
        "not": "capo_connectcases.types.case_filter.CaseFilter",
    },
    closed=True,
)


class CaseFilterTagMember(TypedDict, closed=True):
    tag: "capo_connectcases.types.tag_filter.TagFilter"


class CaseFilterAndAllMember(TypedDict, closed=True):
    andAll: "capo_connectcases.types.case_filter_list.CaseFilterList"


class CaseFilterOrAllMember(TypedDict, closed=True):
    orAll: "capo_connectcases.types.case_filter_list.CaseFilterList"


CaseFilter: TypeAlias = (
    CaseFilterFieldMember
    | CaseFilterNotMember
    | CaseFilterTagMember
    | CaseFilterAndAllMember
    | CaseFilterOrAllMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CaseFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CaseFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "field" in value:
        import capo_connectcases.types.field_filter

        return {
            "field": capo_connectcases.types.field_filter._serialize_json(
                value["field"]
            )
        }
    elif "not" in value:
        import capo_connectcases.types.case_filter

        return {
            "not": capo_connectcases.types.case_filter._serialize_json(value["not"])
        }
    elif "tag" in value:
        import capo_connectcases.types.tag_filter

        return {"tag": capo_connectcases.types.tag_filter._serialize_json(value["tag"])}
    elif "andAll" in value:
        import capo_connectcases.types.case_filter_list

        return {
            "andAll": capo_connectcases.types.case_filter_list._serialize_json(
                value["andAll"]
            )
        }
    elif "orAll" in value:
        import capo_connectcases.types.case_filter_list

        return {
            "orAll": capo_connectcases.types.case_filter_list._serialize_json(
                value["orAll"]
            )
        }
    else:
        raise SerializationError("CaseFilter: no variant present")
