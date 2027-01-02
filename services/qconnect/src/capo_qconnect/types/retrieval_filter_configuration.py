"""Generated from Smithy shape ``com.amazonaws.qconnect#RetrievalFilterConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_qconnect.errors import SerializationError
from capo_qconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qconnect.types.filter_attribute
    import capo_qconnect.types.retrieval_filter_list


class RetrievalFilterConfigurationAndAllMember(TypedDict, closed=True):
    andAll: "capo_qconnect.types.retrieval_filter_list.RetrievalFilterList"


class RetrievalFilterConfigurationEqualsMember(TypedDict, closed=True):
    equals: "capo_qconnect.types.filter_attribute.FilterAttribute"


class RetrievalFilterConfigurationGreaterThanMember(TypedDict, closed=True):
    greaterThan: "capo_qconnect.types.filter_attribute.FilterAttribute"


class RetrievalFilterConfigurationGreaterThanOrEqualsMember(TypedDict, closed=True):
    greaterThanOrEquals: "capo_qconnect.types.filter_attribute.FilterAttribute"


RetrievalFilterConfigurationInMember = TypedDict(
    "RetrievalFilterConfigurationInMember",
    {
        "in": "capo_qconnect.types.filter_attribute.FilterAttribute",
    },
    closed=True,
)


class RetrievalFilterConfigurationLessThanMember(TypedDict, closed=True):
    lessThan: "capo_qconnect.types.filter_attribute.FilterAttribute"


class RetrievalFilterConfigurationLessThanOrEqualsMember(TypedDict, closed=True):
    lessThanOrEquals: "capo_qconnect.types.filter_attribute.FilterAttribute"


class RetrievalFilterConfigurationListContainsMember(TypedDict, closed=True):
    listContains: "capo_qconnect.types.filter_attribute.FilterAttribute"


class RetrievalFilterConfigurationNotEqualsMember(TypedDict, closed=True):
    notEquals: "capo_qconnect.types.filter_attribute.FilterAttribute"


class RetrievalFilterConfigurationNotInMember(TypedDict, closed=True):
    notIn: "capo_qconnect.types.filter_attribute.FilterAttribute"


class RetrievalFilterConfigurationOrAllMember(TypedDict, closed=True):
    orAll: "capo_qconnect.types.retrieval_filter_list.RetrievalFilterList"


class RetrievalFilterConfigurationStartsWithMember(TypedDict, closed=True):
    startsWith: "capo_qconnect.types.filter_attribute.FilterAttribute"


class RetrievalFilterConfigurationStringContainsMember(TypedDict, closed=True):
    stringContains: "capo_qconnect.types.filter_attribute.FilterAttribute"


RetrievalFilterConfiguration: TypeAlias = (
    RetrievalFilterConfigurationAndAllMember
    | RetrievalFilterConfigurationEqualsMember
    | RetrievalFilterConfigurationGreaterThanMember
    | RetrievalFilterConfigurationGreaterThanOrEqualsMember
    | RetrievalFilterConfigurationInMember
    | RetrievalFilterConfigurationLessThanMember
    | RetrievalFilterConfigurationLessThanOrEqualsMember
    | RetrievalFilterConfigurationListContainsMember
    | RetrievalFilterConfigurationNotEqualsMember
    | RetrievalFilterConfigurationNotInMember
    | RetrievalFilterConfigurationOrAllMember
    | RetrievalFilterConfigurationStartsWithMember
    | RetrievalFilterConfigurationStringContainsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RetrievalFilterConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RetrievalFilterConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "andAll" in value:
        import capo_qconnect.types.retrieval_filter_list

        return {
            "andAll": capo_qconnect.types.retrieval_filter_list._serialize_json(
                value["andAll"]
            )
        }
    elif "equals" in value:
        import capo_qconnect.types.filter_attribute

        return {
            "equals": capo_qconnect.types.filter_attribute._serialize_json(
                value["equals"]
            )
        }
    elif "greaterThan" in value:
        import capo_qconnect.types.filter_attribute

        return {
            "greaterThan": capo_qconnect.types.filter_attribute._serialize_json(
                value["greaterThan"]
            )
        }
    elif "greaterThanOrEquals" in value:
        import capo_qconnect.types.filter_attribute

        return {
            "greaterThanOrEquals": capo_qconnect.types.filter_attribute._serialize_json(
                value["greaterThanOrEquals"]
            )
        }
    elif "in" in value:
        import capo_qconnect.types.filter_attribute

        return {"in": capo_qconnect.types.filter_attribute._serialize_json(value["in"])}
    elif "lessThan" in value:
        import capo_qconnect.types.filter_attribute

        return {
            "lessThan": capo_qconnect.types.filter_attribute._serialize_json(
                value["lessThan"]
            )
        }
    elif "lessThanOrEquals" in value:
        import capo_qconnect.types.filter_attribute

        return {
            "lessThanOrEquals": capo_qconnect.types.filter_attribute._serialize_json(
                value["lessThanOrEquals"]
            )
        }
    elif "listContains" in value:
        import capo_qconnect.types.filter_attribute

        return {
            "listContains": capo_qconnect.types.filter_attribute._serialize_json(
                value["listContains"]
            )
        }
    elif "notEquals" in value:
        import capo_qconnect.types.filter_attribute

        return {
            "notEquals": capo_qconnect.types.filter_attribute._serialize_json(
                value["notEquals"]
            )
        }
    elif "notIn" in value:
        import capo_qconnect.types.filter_attribute

        return {
            "notIn": capo_qconnect.types.filter_attribute._serialize_json(
                value["notIn"]
            )
        }
    elif "orAll" in value:
        import capo_qconnect.types.retrieval_filter_list

        return {
            "orAll": capo_qconnect.types.retrieval_filter_list._serialize_json(
                value["orAll"]
            )
        }
    elif "startsWith" in value:
        import capo_qconnect.types.filter_attribute

        return {
            "startsWith": capo_qconnect.types.filter_attribute._serialize_json(
                value["startsWith"]
            )
        }
    elif "stringContains" in value:
        import capo_qconnect.types.filter_attribute

        return {
            "stringContains": capo_qconnect.types.filter_attribute._serialize_json(
                value["stringContains"]
            )
        }
    else:
        raise SerializationError("RetrievalFilterConfiguration: no variant present")


def _redact_sensitive(value: RetrievalFilterConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "andAll" in value:
        import capo_qconnect.types.retrieval_filter_list

        out["andAll"] = capo_qconnect.types.retrieval_filter_list._redact_sensitive(
            value["andAll"]
        )
    if "equals" in value:
        import capo_qconnect.types.filter_attribute

        out["equals"] = capo_qconnect.types.filter_attribute._redact_sensitive(
            value["equals"]
        )
    if "greaterThan" in value:
        import capo_qconnect.types.filter_attribute

        out["greaterThan"] = capo_qconnect.types.filter_attribute._redact_sensitive(
            value["greaterThan"]
        )
    if "greaterThanOrEquals" in value:
        import capo_qconnect.types.filter_attribute

        out["greaterThanOrEquals"] = (
            capo_qconnect.types.filter_attribute._redact_sensitive(
                value["greaterThanOrEquals"]
            )
        )
    if "in" in value:
        import capo_qconnect.types.filter_attribute

        out["in"] = capo_qconnect.types.filter_attribute._redact_sensitive(value["in"])
    if "lessThan" in value:
        import capo_qconnect.types.filter_attribute

        out["lessThan"] = capo_qconnect.types.filter_attribute._redact_sensitive(
            value["lessThan"]
        )
    if "lessThanOrEquals" in value:
        import capo_qconnect.types.filter_attribute

        out["lessThanOrEquals"] = (
            capo_qconnect.types.filter_attribute._redact_sensitive(
                value["lessThanOrEquals"]
            )
        )
    if "listContains" in value:
        import capo_qconnect.types.filter_attribute

        out["listContains"] = capo_qconnect.types.filter_attribute._redact_sensitive(
            value["listContains"]
        )
    if "notEquals" in value:
        import capo_qconnect.types.filter_attribute

        out["notEquals"] = capo_qconnect.types.filter_attribute._redact_sensitive(
            value["notEquals"]
        )
    if "notIn" in value:
        import capo_qconnect.types.filter_attribute

        out["notIn"] = capo_qconnect.types.filter_attribute._redact_sensitive(
            value["notIn"]
        )
    if "orAll" in value:
        import capo_qconnect.types.retrieval_filter_list

        out["orAll"] = capo_qconnect.types.retrieval_filter_list._redact_sensitive(
            value["orAll"]
        )
    if "startsWith" in value:
        import capo_qconnect.types.filter_attribute

        out["startsWith"] = capo_qconnect.types.filter_attribute._redact_sensitive(
            value["startsWith"]
        )
    if "stringContains" in value:
        import capo_qconnect.types.filter_attribute

        out["stringContains"] = capo_qconnect.types.filter_attribute._redact_sensitive(
            value["stringContains"]
        )
    return out
