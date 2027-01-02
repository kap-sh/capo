"""Generated from Smithy shape ``com.amazonaws.autoscaling#TargetGroupARNs``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.xml_string_max_len511

TargetGroupARNs: TypeAlias = list[
    "capo_auto_scaling.types.xml_string_max_len511.XmlStringMaxLen511"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: TargetGroupARNs, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _deserialize_query(el: Element) -> TargetGroupARNs:
    out: TargetGroupARNs = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _serialize_query_flat(
    value: TargetGroupARNs, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_query_flat(parent: Element, tag: str) -> TargetGroupARNs:
    out: TargetGroupARNs = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
