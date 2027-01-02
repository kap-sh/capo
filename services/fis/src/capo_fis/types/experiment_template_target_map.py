"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateTargetMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_template_target
    import capo_fis.types.experiment_template_target_name

ExperimentTemplateTargetMap: TypeAlias = dict[
    "capo_fis.types.experiment_template_target_name.ExperimentTemplateTargetName",
    "capo_fis.types.experiment_template_target.ExperimentTemplateTarget",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentTemplateTargetMap:
    out: ExperimentTemplateTargetMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_fis.types.experiment_template_target

        out[key] = capo_fis.types.experiment_template_target._deserialize_json(value)
    return out
