"""Generated from Smithy shape ``com.amazonaws.route53#CreateHealthCheckSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.health_check_nonce
    import capo_route_53.types.health_check_source_config
    import capo_route_53.types.tag_list


class CreateHealthCheckSourceRequest(TypedDict, closed=True):
    caller_reference: NotRequired[
        "capo_route_53.types.health_check_nonce.HealthCheckNonce"
    ]
    """<p>A unique, case-sensitive identifier that ensures that the operation completes no more than one time. If you retry a <code>CreateHealthCheckSource</code> request with the same <code>CallerReference</code> and the same settings as a previous request, Route 53 returns the existing health check source without creating a duplicate. If that health check source has a status of <code>CREATE_FAILED</code>, Route 53 tries to create it again. To create a new health check source after a failure, specify a new value for <code>CallerReference</code>. If a health check source with the same <code>CallerReference</code> already exists and the settings differ, Route 53 returns a <code>HealthCheckSourceAlreadyExists</code> error.</p>"""
    health_check_source_config: (
        "capo_route_53.types.health_check_source_config.HealthCheckSourceConfig"
    )
    """<p>A complex type that contains the virtual private cloud (VPC), subnets, and security groups for the health check source.</p>"""
    tags: NotRequired["capo_route_53.types.tag_list.TagList"]
    """<p>A complex type that contains a list of the tags that you want to apply to the health check source when you create it.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: CreateHealthCheckSourceRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    if "caller_reference" in value:
        SubElement(el, "CallerReference").text = str(value["caller_reference"])
    import capo_route_53.types.health_check_source_config

    capo_route_53.types.health_check_source_config._serialize_xml(
        value["health_check_source_config"], el, "HealthCheckSourceConfig"
    )
    if "tags" in value:
        import capo_route_53.types.tag_list

        capo_route_53.types.tag_list._serialize_xml(value["tags"], el, "Tags")
