"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#KeyUsageProperty``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_pca_connector_ad.errors import DeserializationError, SerializationError
from capo_pca_connector_ad.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.key_usage_property_flags
    import capo_pca_connector_ad.types.key_usage_property_type


class KeyUsagePropertyPropertyTypeMember(TypedDict, closed=True):
    PropertyType: (
        "capo_pca_connector_ad.types.key_usage_property_type.KeyUsagePropertyType"
    )


class KeyUsagePropertyPropertyFlagsMember(TypedDict, closed=True):
    PropertyFlags: (
        "capo_pca_connector_ad.types.key_usage_property_flags.KeyUsagePropertyFlags"
    )


KeyUsageProperty: TypeAlias = (
    KeyUsagePropertyPropertyTypeMember
    | KeyUsagePropertyPropertyFlagsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: KeyUsageProperty) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"KeyUsageProperty: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "PropertyType" in value:
        import capo_pca_connector_ad.types.key_usage_property_type

        return {
            "PropertyType": capo_pca_connector_ad.types.key_usage_property_type._serialize_json(
                value["PropertyType"]
            )
        }
    elif "PropertyFlags" in value:
        import capo_pca_connector_ad.types.key_usage_property_flags

        return {
            "PropertyFlags": capo_pca_connector_ad.types.key_usage_property_flags._serialize_json(
                value["PropertyFlags"]
            )
        }
    else:
        raise SerializationError("KeyUsageProperty: no variant present")


def _deserialize_json(data: dict) -> KeyUsageProperty:
    if data.get("PropertyType") is not None:
        import capo_pca_connector_ad.types.key_usage_property_type

        return {
            "PropertyType": capo_pca_connector_ad.types.key_usage_property_type._deserialize_json(
                data["PropertyType"]
            )
        }
    elif data.get("PropertyFlags") is not None:
        import capo_pca_connector_ad.types.key_usage_property_flags

        return {
            "PropertyFlags": capo_pca_connector_ad.types.key_usage_property_flags._deserialize_json(
                data["PropertyFlags"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("KeyUsageProperty: no recognized variant key")
