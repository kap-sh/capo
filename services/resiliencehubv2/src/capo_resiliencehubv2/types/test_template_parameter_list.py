"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestTemplateParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.test_template_parameter

TestTemplateParameterList: TypeAlias = list[
    "capo_resiliencehubv2.types.test_template_parameter.TestTemplateParameter"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TestTemplateParameterList:
    import capo_resiliencehubv2.types.test_template_parameter

    out: TestTemplateParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehubv2.types.test_template_parameter._deserialize_json(item)
        )
    return out
