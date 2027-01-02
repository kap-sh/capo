"""Generated from Smithy shape ``com.amazonaws.efs#LifecycleConfigurationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.lifecycle_policies


class LifecycleConfigurationDescription(TypedDict, closed=True):
    lifecycle_policies: NotRequired[
        "capo_efs.types.lifecycle_policies.LifecyclePolicies"
    ]
    """<p>An array of lifecycle management policies. EFS supports a maximum of one policy per file system.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LifecycleConfigurationDescription:
    out: LifecycleConfigurationDescription = {}  # type: ignore[typeddict-item]
    if data.get("LifecyclePolicies") is not None:
        import capo_efs.types.lifecycle_policies

        out["lifecycle_policies"] = capo_efs.types.lifecycle_policies._deserialize_json(
            data["LifecyclePolicies"]
        )
    return out
