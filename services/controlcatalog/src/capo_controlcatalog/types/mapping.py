"""Generated from Smithy shape ``com.amazonaws.controlcatalog#Mapping``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_controlcatalog.errors import DeserializationError
from capo_controlcatalog.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_controlcatalog.types.common_control_mapping_details
    import capo_controlcatalog.types.framework_mapping_details
    import capo_controlcatalog.types.related_control_mapping_details


class MappingFrameworkMember(TypedDict, closed=True):
    Framework: (
        "capo_controlcatalog.types.framework_mapping_details.FrameworkMappingDetails"
    )


class MappingCommonControlMember(TypedDict, closed=True):
    CommonControl: "capo_controlcatalog.types.common_control_mapping_details.CommonControlMappingDetails"


class MappingRelatedControlMember(TypedDict, closed=True):
    RelatedControl: "capo_controlcatalog.types.related_control_mapping_details.RelatedControlMappingDetails"


Mapping: TypeAlias = (
    MappingFrameworkMember
    | MappingCommonControlMember
    | MappingRelatedControlMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Mapping:
    if data.get("Framework") is not None:
        import capo_controlcatalog.types.framework_mapping_details

        return {
            "Framework": capo_controlcatalog.types.framework_mapping_details._deserialize_json(
                data["Framework"]
            )
        }
    elif data.get("CommonControl") is not None:
        import capo_controlcatalog.types.common_control_mapping_details

        return {
            "CommonControl": capo_controlcatalog.types.common_control_mapping_details._deserialize_json(
                data["CommonControl"]
            )
        }
    elif data.get("RelatedControl") is not None:
        import capo_controlcatalog.types.related_control_mapping_details

        return {
            "RelatedControl": capo_controlcatalog.types.related_control_mapping_details._deserialize_json(
                data["RelatedControl"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Mapping: no recognized variant key")
