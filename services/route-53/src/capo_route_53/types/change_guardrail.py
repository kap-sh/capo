"""Generated from Smithy shape ``com.amazonaws.route53#ChangeGuardrail``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.change_guardrail_name
    import capo_route_53.types.change_guardrail_status


class ChangeGuardrail(TypedDict, closed=True):
    name: "capo_route_53.types.change_guardrail_name.ChangeGuardrailName"
    """<p>The name of the guardrail. Valid values are the following:</p> <dl> <dt>NS_FORMAT_CHECK</dt> <dd> <p>This guardrail rejects an NS record whose value looks like a Route 53 name server but isn't one.</p> </dd> <dt>NS_DELEGATION_AUTHORITY_CHECK</dt> <dd> <p>This guardrail rejects an NS record that delegates a subdomain to Route 53 name servers that don't host it.</p> <p>This guardrail applies only to public hosted zones.</p> </dd> <dt>NS_OCCLUSION_CHECK</dt> <dd> <p>This guardrail rejects a change that leaves records under a delegated subdomain, where resolvers never use them.</p> </dd> <dt>ALIAS_TARGET_CHECK</dt> <dd> <p>This guardrail rejects deleting a record that an alias record in the same hosted zone points to.</p> </dd> <dt>ACTIVE_RECORD_CHECK</dt> <dd> <p>This guardrail rejects deleting a record that still receives DNS queries, if no other record with the same name and type remains to answer them.</p> </dd> <dt>ACTIVE_DELEGATION_CHECK</dt> <dd> <p>This guardrail rejects deleting the NS record for a subdomain while resolvers are still referred to it.</p> </dd> </dl> <p>The tier of the hosted zone determines which guardrails it includes and which ones you can turn on.</p>"""
    status: "capo_route_53.types.change_guardrail_status.ChangeGuardrailStatus"
    """<p>The status of the guardrail. Valid values are the following:</p> <dl> <dt>ENABLED</dt> <dd> <p> <code>ENABLED</code> means that the guardrail is turned on.</p> </dd> <dt>DISABLED</dt> <dd> <p> <code>DISABLED</code> means that the guardrail is turned off.</p> </dd> </dl>"""


# --- restXml ser/de ---
def _serialize_xml(value: ChangeGuardrail, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_route_53.types.change_guardrail_name

    capo_route_53.types.change_guardrail_name._serialize_xml(value["name"], el, "Name")
    import capo_route_53.types.change_guardrail_status

    capo_route_53.types.change_guardrail_status._serialize_xml(
        value["status"], el, "Status"
    )


def _deserialize_xml(el: Element) -> ChangeGuardrail:
    out: ChangeGuardrail = {}  # type: ignore[typeddict-item]
    child_name = el.find("Name")
    if child_name is not None:
        import capo_route_53.types.change_guardrail_name

        out["name"] = capo_route_53.types.change_guardrail_name._deserialize_xml(
            child_name
        )
    else:
        import typing

        out["name"] = typing.cast(
            "capo_route_53.types.change_guardrail_name.ChangeGuardrailName", ""
        )
    child_status = el.find("Status")
    if child_status is not None:
        import capo_route_53.types.change_guardrail_status

        out["status"] = capo_route_53.types.change_guardrail_status._deserialize_xml(
            child_status
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_route_53.types.change_guardrail_status.ChangeGuardrailStatus", ""
        )
    return out
