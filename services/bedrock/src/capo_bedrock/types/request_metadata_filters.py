"""Generated from Smithy shape ``com.amazonaws.bedrock#RequestMetadataFilters``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock.errors import DeserializationError, SerializationError
from capo_bedrock.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock.types.request_metadata_filters_list
    import capo_bedrock.types.request_metadata_map


class RequestMetadataFiltersEqualsMember(TypedDict, closed=True):
    equals: "capo_bedrock.types.request_metadata_map.RequestMetadataMap"


class RequestMetadataFiltersNotEqualsMember(TypedDict, closed=True):
    notEquals: "capo_bedrock.types.request_metadata_map.RequestMetadataMap"


class RequestMetadataFiltersAndAllMember(TypedDict, closed=True):
    andAll: (
        "capo_bedrock.types.request_metadata_filters_list.RequestMetadataFiltersList"
    )


class RequestMetadataFiltersOrAllMember(TypedDict, closed=True):
    orAll: "capo_bedrock.types.request_metadata_filters_list.RequestMetadataFiltersList"


RequestMetadataFilters: TypeAlias = (
    RequestMetadataFiltersEqualsMember
    | RequestMetadataFiltersNotEqualsMember
    | RequestMetadataFiltersAndAllMember
    | RequestMetadataFiltersOrAllMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RequestMetadataFilters) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RequestMetadataFilters: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "equals" in value:
        import capo_bedrock.types.request_metadata_map

        return {
            "equals": capo_bedrock.types.request_metadata_map._serialize_json(
                value["equals"]
            )
        }
    elif "notEquals" in value:
        import capo_bedrock.types.request_metadata_map

        return {
            "notEquals": capo_bedrock.types.request_metadata_map._serialize_json(
                value["notEquals"]
            )
        }
    elif "andAll" in value:
        import capo_bedrock.types.request_metadata_filters_list

        return {
            "andAll": capo_bedrock.types.request_metadata_filters_list._serialize_json(
                value["andAll"]
            )
        }
    elif "orAll" in value:
        import capo_bedrock.types.request_metadata_filters_list

        return {
            "orAll": capo_bedrock.types.request_metadata_filters_list._serialize_json(
                value["orAll"]
            )
        }
    else:
        raise SerializationError("RequestMetadataFilters: no variant present")


def _deserialize_json(data: dict) -> RequestMetadataFilters:
    if data.get("equals") is not None:
        import capo_bedrock.types.request_metadata_map

        return {
            "equals": capo_bedrock.types.request_metadata_map._deserialize_json(
                data["equals"]
            )
        }
    elif data.get("notEquals") is not None:
        import capo_bedrock.types.request_metadata_map

        return {
            "notEquals": capo_bedrock.types.request_metadata_map._deserialize_json(
                data["notEquals"]
            )
        }
    elif data.get("andAll") is not None:
        import capo_bedrock.types.request_metadata_filters_list

        return {
            "andAll": capo_bedrock.types.request_metadata_filters_list._deserialize_json(
                data["andAll"]
            )
        }
    elif data.get("orAll") is not None:
        import capo_bedrock.types.request_metadata_filters_list

        return {
            "orAll": capo_bedrock.types.request_metadata_filters_list._deserialize_json(
                data["orAll"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("RequestMetadataFilters: no recognized variant key")


def _redact_sensitive(value: RequestMetadataFilters) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "equals" in value:
        out["equals"] = "*** Sensitive Data Redacted ***"
    if "notEquals" in value:
        out["notEquals"] = "*** Sensitive Data Redacted ***"
    if "andAll" in value:
        import capo_bedrock.types.request_metadata_filters_list

        out["andAll"] = (
            capo_bedrock.types.request_metadata_filters_list._redact_sensitive(
                value["andAll"]
            )
        )
    if "orAll" in value:
        import capo_bedrock.types.request_metadata_filters_list

        out["orAll"] = (
            capo_bedrock.types.request_metadata_filters_list._redact_sensitive(
                value["orAll"]
            )
        )
    return out
