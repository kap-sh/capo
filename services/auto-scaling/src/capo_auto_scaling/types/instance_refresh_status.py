"""Generated from Smithy shape ``com.amazonaws.autoscaling#InstanceRefreshStatus``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

InstanceRefreshStatus: TypeAlias = Literal[
    "Pending",
    "InProgress",
    "Successful",
    "Failed",
    "Cancelling",
    "Cancelled",
    "RollbackInProgress",
    "RollbackFailed",
    "RollbackSuccessful",
    "Baking",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> InstanceRefreshStatus:
    return cast(InstanceRefreshStatus, text)


def _deserialize_query(el: Element) -> InstanceRefreshStatus:
    return _from_query_text(el.text or "")
