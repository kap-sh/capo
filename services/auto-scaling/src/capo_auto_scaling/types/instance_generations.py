"""Generated from Smithy shape ``com.amazonaws.autoscaling#InstanceGenerations``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.instance_generation

InstanceGenerations: TypeAlias = list[
    "capo_auto_scaling.types.instance_generation.InstanceGeneration"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: InstanceGenerations, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_auto_scaling.types.instance_generation

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_auto_scaling.types.instance_generation._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _deserialize_query(el: Element) -> InstanceGenerations:
    import capo_auto_scaling.types.instance_generation

    out: InstanceGenerations = []
    for child in el.findall("member"):
        out.append(
            capo_auto_scaling.types.instance_generation._deserialize_query(child)
        )
    return out


def _serialize_query_flat(
    value: InstanceGenerations, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_auto_scaling.types.instance_generation

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_auto_scaling.types.instance_generation._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_query_flat(parent: Element, tag: str) -> InstanceGenerations:
    import capo_auto_scaling.types.instance_generation

    out: InstanceGenerations = []
    for child in parent.findall(tag):
        out.append(
            capo_auto_scaling.types.instance_generation._deserialize_query(child)
        )
    return out
