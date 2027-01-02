"""Generated from Smithy shape ``com.amazonaws.sfn#ValidateStateMachineDefinitionDiagnosticList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_sfn.types.validate_state_machine_definition_diagnostic

ValidateStateMachineDefinitionDiagnosticList: TypeAlias = list[
    "capo_sfn.types.validate_state_machine_definition_diagnostic.ValidateStateMachineDefinitionDiagnostic"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: list,
) -> ValidateStateMachineDefinitionDiagnosticList:
    import capo_sfn.types.validate_state_machine_definition_diagnostic

    out: ValidateStateMachineDefinitionDiagnosticList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sfn.types.validate_state_machine_definition_diagnostic._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: ValidateStateMachineDefinitionDiagnosticList) -> list[Any]:
    import capo_sfn.types.validate_state_machine_definition_diagnostic

    return [
        capo_sfn.types.validate_state_machine_definition_diagnostic._redact_sensitive(
            item
        )
        for item in value
    ]
