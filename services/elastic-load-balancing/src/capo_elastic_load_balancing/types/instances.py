"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#Instances``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.instance

Instances: TypeAlias = list["capo_elastic_load_balancing.types.instance.Instance"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: Instances, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing.types.instance

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing.types.instance._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _deserialize_query(el: Element) -> Instances:
    import capo_elastic_load_balancing.types.instance

    out: Instances = []
    for child in el.findall("member"):
        out.append(capo_elastic_load_balancing.types.instance._deserialize_query(child))
    return out


def _serialize_query_flat(
    value: Instances, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing.types.instance

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing.types.instance._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_query_flat(parent: Element, tag: str) -> Instances:
    import capo_elastic_load_balancing.types.instance

    out: Instances = []
    for child in parent.findall(tag):
        out.append(capo_elastic_load_balancing.types.instance._deserialize_query(child))
    return out
