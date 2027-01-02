"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestTemplateActionParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.test_template_action_param_key
    import capo_resiliencehubv2.types.test_template_action_param_value

TestTemplateActionParameters: TypeAlias = dict[
    "capo_resiliencehubv2.types.test_template_action_param_key.TestTemplateActionParamKey",
    "capo_resiliencehubv2.types.test_template_action_param_value.TestTemplateActionParamValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: TestTemplateActionParameters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> TestTemplateActionParameters:
    out: TestTemplateActionParameters = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
