"""Generated from Smithy shape ``com.amazonaws.autoscaling#LifecycleHooks``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.lifecycle_hook

LifecycleHooks: TypeAlias = list["capo_auto_scaling.types.lifecycle_hook.LifecycleHook"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> LifecycleHooks:
    import capo_auto_scaling.types.lifecycle_hook

    out: LifecycleHooks = []
    for child in el.findall("member"):
        out.append(capo_auto_scaling.types.lifecycle_hook._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> LifecycleHooks:
    import capo_auto_scaling.types.lifecycle_hook

    out: LifecycleHooks = []
    for child in parent.findall(tag):
        out.append(capo_auto_scaling.types.lifecycle_hook._deserialize_query(child))
    return out
