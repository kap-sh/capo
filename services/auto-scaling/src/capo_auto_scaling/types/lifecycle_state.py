"""Generated from Smithy shape ``com.amazonaws.autoscaling#LifecycleState``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

LifecycleState: TypeAlias = Literal[
    "Pending",
    "Pending:Wait",
    "Pending:Proceed",
    "Quarantined",
    "InService",
    "Terminating",
    "Terminating:Wait",
    "Terminating:Proceed",
    "Terminating:Retained",
    "Terminated",
    "Detaching",
    "Detached",
    "EnteringStandby",
    "Standby",
    "ReplacingRootVolume",
    "ReplacingRootVolume:Wait",
    "ReplacingRootVolume:Proceed",
    "RootVolumeReplaced",
    "Warmed:Pending",
    "Warmed:Pending:Wait",
    "Warmed:Pending:Proceed",
    "Warmed:Pending:Retained",
    "Warmed:Terminating",
    "Warmed:Terminating:Wait",
    "Warmed:Terminating:Proceed",
    "Warmed:Terminating:Retained",
    "Warmed:Terminated",
    "Warmed:Stopped",
    "Warmed:Running",
    "Warmed:Hibernated",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> LifecycleState:
    return cast(LifecycleState, text)


def _deserialize_query(el: Element) -> LifecycleState:
    return _from_query_text(el.text or "")
