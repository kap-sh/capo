"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#StepInputParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.step_input
    import capo_migrationhuborchestrator.types.step_input_parameters_key

StepInputParameters: TypeAlias = dict[
    "capo_migrationhuborchestrator.types.step_input_parameters_key.StepInputParametersKey",
    "capo_migrationhuborchestrator.types.step_input.StepInput",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: StepInputParameters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_migrationhuborchestrator.types.step_input

        out[key] = capo_migrationhuborchestrator.types.step_input._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> StepInputParameters:
    out: StepInputParameters = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_migrationhuborchestrator.types.step_input

        out[key] = capo_migrationhuborchestrator.types.step_input._deserialize_json(
            value
        )
    return out
