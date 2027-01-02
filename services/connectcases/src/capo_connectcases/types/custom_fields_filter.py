"""Generated from Smithy shape ``com.amazonaws.connectcases#CustomFieldsFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connectcases.errors import SerializationError
from capo_connectcases.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connectcases.types.custom_fields_filter
    import capo_connectcases.types.custom_fields_filter_list
    import capo_connectcases.types.field_filter


class CustomFieldsFilterFieldMember(TypedDict, closed=True):
    field: "capo_connectcases.types.field_filter.FieldFilter"


CustomFieldsFilterNotMember = TypedDict(
    "CustomFieldsFilterNotMember",
    {
        "not": "capo_connectcases.types.custom_fields_filter.CustomFieldsFilter",
    },
    closed=True,
)


class CustomFieldsFilterAndAllMember(TypedDict, closed=True):
    andAll: "capo_connectcases.types.custom_fields_filter_list.CustomFieldsFilterList"


class CustomFieldsFilterOrAllMember(TypedDict, closed=True):
    orAll: "capo_connectcases.types.custom_fields_filter_list.CustomFieldsFilterList"


CustomFieldsFilter: TypeAlias = (
    CustomFieldsFilterFieldMember
    | CustomFieldsFilterNotMember
    | CustomFieldsFilterAndAllMember
    | CustomFieldsFilterOrAllMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CustomFieldsFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CustomFieldsFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "field" in value:
        import capo_connectcases.types.field_filter

        return {
            "field": capo_connectcases.types.field_filter._serialize_json(
                value["field"]
            )
        }
    elif "not" in value:
        import capo_connectcases.types.custom_fields_filter

        return {
            "not": capo_connectcases.types.custom_fields_filter._serialize_json(
                value["not"]
            )
        }
    elif "andAll" in value:
        import capo_connectcases.types.custom_fields_filter_list

        return {
            "andAll": capo_connectcases.types.custom_fields_filter_list._serialize_json(
                value["andAll"]
            )
        }
    elif "orAll" in value:
        import capo_connectcases.types.custom_fields_filter_list

        return {
            "orAll": capo_connectcases.types.custom_fields_filter_list._serialize_json(
                value["orAll"]
            )
        }
    else:
        raise SerializationError("CustomFieldsFilter: no variant present")
