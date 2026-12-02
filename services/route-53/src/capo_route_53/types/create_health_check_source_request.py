"""Generated from Smithy shape ``com.amazonaws.route53#CreateHealthCheckSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement
from capo_route_53.errors import DeserializationError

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
def serialize_xml(
    value: CreateHealthCheckSourceRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    if "caller_reference" in value:
        SubElement(el, "CallerReference").text = str(value["caller_reference"])
    import capo_route_53.types.health_check_source_config

    capo_route_53.types.health_check_source_config.serialize_xml(
        value["health_check_source_config"], el, "HealthCheckSourceConfig"
    )
    if "tags" in value:
        import capo_route_53.types.tag_list

        capo_route_53.types.tag_list.serialize_xml(value["tags"], el, "Tags")


def deserialize_xml(el: Element) -> CreateHealthCheckSourceRequest:
    out: CreateHealthCheckSourceRequest = {}  # type: ignore[typeddict-item]
    child_caller_reference = el.find("CallerReference")
    if child_caller_reference is not None:
        out["caller_reference"] = str(child_caller_reference.text or "")
    child_health_check_source_config = el.find("HealthCheckSourceConfig")
    if child_health_check_source_config is not None:
        import capo_route_53.types.health_check_source_config

        out["health_check_source_config"] = (
            capo_route_53.types.health_check_source_config.deserialize_xml(
                child_health_check_source_config
            )
        )
    else:
        raise DeserializationError(
            "CreateHealthCheckSourceRequest.health_check_source_config required"
        )
    child_tags = el.find("Tags")
    if child_tags is not None:
        import capo_route_53.types.tag_list

        out["tags"] = capo_route_53.types.tag_list.deserialize_xml(child_tags)
    return out
