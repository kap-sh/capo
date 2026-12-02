"""Generated from Smithy shape ``com.amazonaws.context#SearchFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError, SerializationError
from capo_context.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_context.types.filter_attribute
    import capo_context.types.search_filter_list


class SearchFilterEqualToMember(TypedDict, closed=True):
    equalTo: "capo_context.types.filter_attribute.FilterAttribute"


class SearchFilterNotEqualToMember(TypedDict, closed=True):
    notEqualTo: "capo_context.types.filter_attribute.FilterAttribute"


class SearchFilterGreaterThanMember(TypedDict, closed=True):
    greaterThan: "capo_context.types.filter_attribute.FilterAttribute"


class SearchFilterGreaterThanOrEqualToMember(TypedDict, closed=True):
    greaterThanOrEqualTo: "capo_context.types.filter_attribute.FilterAttribute"


class SearchFilterLessThanMember(TypedDict, closed=True):
    lessThan: "capo_context.types.filter_attribute.FilterAttribute"


class SearchFilterLessThanOrEqualToMember(TypedDict, closed=True):
    lessThanOrEqualTo: "capo_context.types.filter_attribute.FilterAttribute"


SearchFilterInMember = TypedDict(
    "SearchFilterInMember",
    {
        "in": "capo_context.types.filter_attribute.FilterAttribute",
    },
    closed=True,
)


class SearchFilterAndAllMember(TypedDict, closed=True):
    andAll: "capo_context.types.search_filter_list.SearchFilterList"


SearchFilter: TypeAlias = (
    SearchFilterEqualToMember
    | SearchFilterNotEqualToMember
    | SearchFilterGreaterThanMember
    | SearchFilterGreaterThanOrEqualToMember
    | SearchFilterLessThanMember
    | SearchFilterLessThanOrEqualToMember
    | SearchFilterInMember
    | SearchFilterAndAllMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SearchFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SearchFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "equalTo" in value:
        import capo_context.types.filter_attribute

        return {
            "equalTo": capo_context.types.filter_attribute.serialize_cbor(
                value["equalTo"]
            )
        }
    elif "notEqualTo" in value:
        import capo_context.types.filter_attribute

        return {
            "notEqualTo": capo_context.types.filter_attribute.serialize_cbor(
                value["notEqualTo"]
            )
        }
    elif "greaterThan" in value:
        import capo_context.types.filter_attribute

        return {
            "greaterThan": capo_context.types.filter_attribute.serialize_cbor(
                value["greaterThan"]
            )
        }
    elif "greaterThanOrEqualTo" in value:
        import capo_context.types.filter_attribute

        return {
            "greaterThanOrEqualTo": capo_context.types.filter_attribute.serialize_cbor(
                value["greaterThanOrEqualTo"]
            )
        }
    elif "lessThan" in value:
        import capo_context.types.filter_attribute

        return {
            "lessThan": capo_context.types.filter_attribute.serialize_cbor(
                value["lessThan"]
            )
        }
    elif "lessThanOrEqualTo" in value:
        import capo_context.types.filter_attribute

        return {
            "lessThanOrEqualTo": capo_context.types.filter_attribute.serialize_cbor(
                value["lessThanOrEqualTo"]
            )
        }
    elif "in" in value:
        import capo_context.types.filter_attribute

        return {"in": capo_context.types.filter_attribute.serialize_cbor(value["in"])}
    elif "andAll" in value:
        import capo_context.types.search_filter_list

        return {
            "andAll": capo_context.types.search_filter_list.serialize_cbor(
                value["andAll"]
            )
        }
    else:
        raise SerializationError("SearchFilter: no variant present")


def deserialize_cbor(data: dict) -> SearchFilter:
    if data.get("equalTo") is not None:
        import capo_context.types.filter_attribute

        return {
            "equalTo": capo_context.types.filter_attribute.deserialize_cbor(
                data["equalTo"]
            )
        }
    elif data.get("notEqualTo") is not None:
        import capo_context.types.filter_attribute

        return {
            "notEqualTo": capo_context.types.filter_attribute.deserialize_cbor(
                data["notEqualTo"]
            )
        }
    elif data.get("greaterThan") is not None:
        import capo_context.types.filter_attribute

        return {
            "greaterThan": capo_context.types.filter_attribute.deserialize_cbor(
                data["greaterThan"]
            )
        }
    elif data.get("greaterThanOrEqualTo") is not None:
        import capo_context.types.filter_attribute

        return {
            "greaterThanOrEqualTo": capo_context.types.filter_attribute.deserialize_cbor(
                data["greaterThanOrEqualTo"]
            )
        }
    elif data.get("lessThan") is not None:
        import capo_context.types.filter_attribute

        return {
            "lessThan": capo_context.types.filter_attribute.deserialize_cbor(
                data["lessThan"]
            )
        }
    elif data.get("lessThanOrEqualTo") is not None:
        import capo_context.types.filter_attribute

        return {
            "lessThanOrEqualTo": capo_context.types.filter_attribute.deserialize_cbor(
                data["lessThanOrEqualTo"]
            )
        }
    elif data.get("in") is not None:
        import capo_context.types.filter_attribute

        return {"in": capo_context.types.filter_attribute.deserialize_cbor(data["in"])}
    elif data.get("andAll") is not None:
        import capo_context.types.search_filter_list

        return {
            "andAll": capo_context.types.search_filter_list.deserialize_cbor(
                data["andAll"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SearchFilter: no recognized variant key")
