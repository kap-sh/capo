"""Generated from Smithy shape ``com.amazonaws.securityir#OptInFeatures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_security_ir.types.opt_in_feature

OptInFeatures: TypeAlias = list["capo_security_ir.types.opt_in_feature.OptInFeature"]


# --- restJson1 ser/de ---
def _serialize_json(value: OptInFeatures) -> list:
    import capo_security_ir.types.opt_in_feature

    out: list = []
    for item in value:
        out.append(capo_security_ir.types.opt_in_feature._serialize_json(item))
    return out


def _deserialize_json(data: list) -> OptInFeatures:
    import capo_security_ir.types.opt_in_feature

    out: OptInFeatures = []
    for item in data:
        if item is None:
            continue
        out.append(capo_security_ir.types.opt_in_feature._deserialize_json(item))
    return out
