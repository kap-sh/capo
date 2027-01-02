"""Generated from Smithy shape ``com.amazonaws.cloudformation#RollbackTriggers``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.rollback_trigger

RollbackTriggers: TypeAlias = list[
    "capo_cloudformation.types.rollback_trigger.RollbackTrigger"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: RollbackTriggers, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.rollback_trigger

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.rollback_trigger._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _deserialize_query(el: Element) -> RollbackTriggers:
    import capo_cloudformation.types.rollback_trigger

    out: RollbackTriggers = []
    for child in el.findall("member"):
        out.append(capo_cloudformation.types.rollback_trigger._deserialize_query(child))
    return out


def _serialize_query_flat(
    value: RollbackTriggers, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_cloudformation.types.rollback_trigger

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_cloudformation.types.rollback_trigger._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_query_flat(parent: Element, tag: str) -> RollbackTriggers:
    import capo_cloudformation.types.rollback_trigger

    out: RollbackTriggers = []
    for child in parent.findall(tag):
        out.append(capo_cloudformation.types.rollback_trigger._deserialize_query(child))
    return out
