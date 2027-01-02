"""Generated from Smithy shape ``com.amazonaws.autoscaling#InstanceLifecyclePolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.retention_triggers


class InstanceLifecyclePolicy(TypedDict, closed=True):
    retention_triggers: NotRequired[
        "capo_auto_scaling.types.retention_triggers.RetentionTriggers"
    ]
    """<p> Specifies the conditions that trigger instance retention behavior. These triggers determine when instances should move to a <code>Retained</code> state instead of automatic termination. This allows you to maintain control over instance management when lifecycles transition and operations fail. </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: InstanceLifecyclePolicy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "retention_triggers" in value:
        import capo_auto_scaling.types.retention_triggers

        capo_auto_scaling.types.retention_triggers._serialize_query(
            value["retention_triggers"], pairs, f"{key_prefix}RetentionTriggers"
        )


def _deserialize_query(el: Element) -> InstanceLifecyclePolicy:
    out: InstanceLifecyclePolicy = {}  # type: ignore[typeddict-item]
    child_retention_triggers = el.find("RetentionTriggers")
    if child_retention_triggers is not None:
        import capo_auto_scaling.types.retention_triggers

        out["retention_triggers"] = (
            capo_auto_scaling.types.retention_triggers._deserialize_query(
                child_retention_triggers
            )
        )
    return out
