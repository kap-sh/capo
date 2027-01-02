"""Generated from Smithy shape ``com.amazonaws.outposts#FormFactorConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.form_factor_config

FormFactorConfigList: TypeAlias = list[
    "capo_outposts.types.form_factor_config.FormFactorConfig"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FormFactorConfigList:
    import capo_outposts.types.form_factor_config

    out: FormFactorConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.form_factor_config._deserialize_json(item))
    return out
