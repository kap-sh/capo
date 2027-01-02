"""Generated from Smithy shape ``com.amazonaws.omics#WorkflowProfileParameterTemplates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.workflow_parameter_template
    import capo_omics.types.workflow_profile_name

WorkflowProfileParameterTemplates: TypeAlias = dict[
    "capo_omics.types.workflow_profile_name.WorkflowProfileName",
    "capo_omics.types.workflow_parameter_template.WorkflowParameterTemplate",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkflowProfileParameterTemplates:
    out: WorkflowProfileParameterTemplates = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_omics.types.workflow_parameter_template

        out[key] = capo_omics.types.workflow_parameter_template._deserialize_json(value)
    return out
