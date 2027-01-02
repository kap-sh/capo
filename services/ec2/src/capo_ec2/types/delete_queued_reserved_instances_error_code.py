"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteQueuedReservedInstancesErrorCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

DeleteQueuedReservedInstancesErrorCode: TypeAlias = Literal[
    "reserved-instances-id-invalid",
    "reserved-instances-not-in-queued-state",
    "unexpected-error",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> DeleteQueuedReservedInstancesErrorCode:
    return cast(DeleteQueuedReservedInstancesErrorCode, text)


def _deserialize_ec2_query(el: Element) -> DeleteQueuedReservedInstancesErrorCode:
    return _from_ec2_query_text(el.text or "")
