"""Generated from Smithy shape ``com.amazonaws.route53#ChangeBatchSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.change_batch_summary

ChangeBatchSummaries: TypeAlias = list[
    "capo_route_53.types.change_batch_summary.ChangeBatchSummary"
]


# --- restXml ser/de ---
def serialize_xml(value: ChangeBatchSummaries, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_route_53.types.change_batch_summary

        capo_route_53.types.change_batch_summary.serialize_xml(
            item, el, "ChangeBatchSummary"
        )


def deserialize_xml(el: Element) -> ChangeBatchSummaries:
    import capo_route_53.types.change_batch_summary

    out: ChangeBatchSummaries = []
    for child in el.findall("ChangeBatchSummary"):
        out.append(capo_route_53.types.change_batch_summary.deserialize_xml(child))
    return out


def serialize_xml_flat(value: ChangeBatchSummaries, parent: Element, tag: str) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_route_53.types.change_batch_summary

        capo_route_53.types.change_batch_summary.serialize_xml(item, parent, tag)


def deserialize_xml_flat(parent: Element, tag: str) -> ChangeBatchSummaries:
    import capo_route_53.types.change_batch_summary

    out: ChangeBatchSummaries = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.change_batch_summary.deserialize_xml(child))
    return out
