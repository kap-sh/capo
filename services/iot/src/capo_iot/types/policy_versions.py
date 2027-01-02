"""Generated from Smithy shape ``com.amazonaws.iot#PolicyVersions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.policy_version

PolicyVersions: TypeAlias = list["capo_iot.types.policy_version.PolicyVersion"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PolicyVersions:
    import capo_iot.types.policy_version

    out: PolicyVersions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.policy_version._deserialize_json(item))
    return out
