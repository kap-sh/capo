"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#TemplateDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_pca_connector_ad.errors import DeserializationError, SerializationError
from capo_pca_connector_ad.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.template_v2
    import capo_pca_connector_ad.types.template_v3
    import capo_pca_connector_ad.types.template_v4


class TemplateDefinitionTemplateV2Member(TypedDict, closed=True):
    TemplateV2: "capo_pca_connector_ad.types.template_v2.TemplateV2"


class TemplateDefinitionTemplateV3Member(TypedDict, closed=True):
    TemplateV3: "capo_pca_connector_ad.types.template_v3.TemplateV3"


class TemplateDefinitionTemplateV4Member(TypedDict, closed=True):
    TemplateV4: "capo_pca_connector_ad.types.template_v4.TemplateV4"


TemplateDefinition: TypeAlias = (
    TemplateDefinitionTemplateV2Member
    | TemplateDefinitionTemplateV3Member
    | TemplateDefinitionTemplateV4Member
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: TemplateDefinition) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TemplateDefinition: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "TemplateV2" in value:
        import capo_pca_connector_ad.types.template_v2

        return {
            "TemplateV2": capo_pca_connector_ad.types.template_v2._serialize_json(
                value["TemplateV2"]
            )
        }
    elif "TemplateV3" in value:
        import capo_pca_connector_ad.types.template_v3

        return {
            "TemplateV3": capo_pca_connector_ad.types.template_v3._serialize_json(
                value["TemplateV3"]
            )
        }
    elif "TemplateV4" in value:
        import capo_pca_connector_ad.types.template_v4

        return {
            "TemplateV4": capo_pca_connector_ad.types.template_v4._serialize_json(
                value["TemplateV4"]
            )
        }
    else:
        raise SerializationError("TemplateDefinition: no variant present")


def _deserialize_json(data: dict) -> TemplateDefinition:
    if data.get("TemplateV2") is not None:
        import capo_pca_connector_ad.types.template_v2

        return {
            "TemplateV2": capo_pca_connector_ad.types.template_v2._deserialize_json(
                data["TemplateV2"]
            )
        }
    elif data.get("TemplateV3") is not None:
        import capo_pca_connector_ad.types.template_v3

        return {
            "TemplateV3": capo_pca_connector_ad.types.template_v3._deserialize_json(
                data["TemplateV3"]
            )
        }
    elif data.get("TemplateV4") is not None:
        import capo_pca_connector_ad.types.template_v4

        return {
            "TemplateV4": capo_pca_connector_ad.types.template_v4._deserialize_json(
                data["TemplateV4"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("TemplateDefinition: no recognized variant key")
