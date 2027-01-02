"""Generated from Smithy shape ``com.amazonaws.iotdeviceadvisor#SuiteDefinitionInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotdeviceadvisor.types.suite_definition_information

SuiteDefinitionInformationList: TypeAlias = list[
    "capo_iotdeviceadvisor.types.suite_definition_information.SuiteDefinitionInformation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SuiteDefinitionInformationList:
    import capo_iotdeviceadvisor.types.suite_definition_information

    out: SuiteDefinitionInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotdeviceadvisor.types.suite_definition_information._deserialize_json(
                item
            )
        )
    return out
