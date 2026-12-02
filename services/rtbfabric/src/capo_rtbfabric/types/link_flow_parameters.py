"""Generated from Smithy shape ``com.amazonaws.rtbfabric#LinkFlowParameters``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_rtbfabric.errors import DeserializationError, SerializationError
from capo_rtbfabric.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_rtbfabric.types.flow_list
    import capo_rtbfabric.types.module_configuration_list


class LinkFlowParametersModulesMember(TypedDict, closed=True):
    modules: "capo_rtbfabric.types.module_configuration_list.ModuleConfigurationList"


class LinkFlowParametersFlowsMember(TypedDict, closed=True):
    flows: "capo_rtbfabric.types.flow_list.FlowList"


LinkFlowParameters: TypeAlias = (
    LinkFlowParametersModulesMember | LinkFlowParametersFlowsMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: LinkFlowParameters) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"LinkFlowParameters: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "modules" in value:
        import capo_rtbfabric.types.module_configuration_list

        return {
            "modules": capo_rtbfabric.types.module_configuration_list.serialize_json(
                value["modules"]
            )
        }
    elif "flows" in value:
        import capo_rtbfabric.types.flow_list

        return {"flows": capo_rtbfabric.types.flow_list.serialize_json(value["flows"])}
    else:
        raise SerializationError("LinkFlowParameters: no variant present")


def deserialize_json(data: dict) -> LinkFlowParameters:
    if data.get("modules") is not None:
        import capo_rtbfabric.types.module_configuration_list

        return {
            "modules": capo_rtbfabric.types.module_configuration_list.deserialize_json(
                data["modules"]
            )
        }
    elif data.get("flows") is not None:
        import capo_rtbfabric.types.flow_list

        return {"flows": capo_rtbfabric.types.flow_list.deserialize_json(data["flows"])}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("LinkFlowParameters: no recognized variant key")
