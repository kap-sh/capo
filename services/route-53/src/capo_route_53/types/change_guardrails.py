"""Generated from Smithy shape ``com.amazonaws.route53#ChangeGuardrails``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.change_guardrail

ChangeGuardrails: TypeAlias = list[
    "capo_route_53.types.change_guardrail.ChangeGuardrail"
]


# --- restXml ser/de ---
def _serialize_xml(value: ChangeGuardrails, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_route_53.types.change_guardrail

        capo_route_53.types.change_guardrail._serialize_xml(item, el, "ChangeGuardrail")


def _deserialize_xml(el: Element) -> ChangeGuardrails:
    import capo_route_53.types.change_guardrail

    out: ChangeGuardrails = []
    for child in el.findall("ChangeGuardrail"):
        out.append(capo_route_53.types.change_guardrail._deserialize_xml(child))
    return out


def _serialize_xml_flat(value: ChangeGuardrails, parent: Element, tag: str) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_route_53.types.change_guardrail

        capo_route_53.types.change_guardrail._serialize_xml(item, parent, tag)


def _deserialize_xml_flat(parent: Element, tag: str) -> ChangeGuardrails:
    import capo_route_53.types.change_guardrail

    out: ChangeGuardrails = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.change_guardrail._deserialize_xml(child))
    return out
