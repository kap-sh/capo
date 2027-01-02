"""Generated from Smithy shape ``com.amazonaws.connectcases#TagPropagationConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.tag_propagation_configuration

TagPropagationConfigurationList: TypeAlias = list[
    "capo_connectcases.types.tag_propagation_configuration.TagPropagationConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TagPropagationConfigurationList) -> list:
    import capo_connectcases.types.tag_propagation_configuration

    out: list = []
    for item in value:
        out.append(
            capo_connectcases.types.tag_propagation_configuration._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> TagPropagationConfigurationList:
    import capo_connectcases.types.tag_propagation_configuration

    out: TagPropagationConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connectcases.types.tag_propagation_configuration._deserialize_json(
                item
            )
        )
    return out
