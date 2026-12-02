"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#AssociatePublisherRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.category_list
    import capo_agent_registry_control.types.client_token
    import capo_agent_registry_control.types.publisher_identifier_arn
    import capo_agent_registry_control.types.registry_record_arn
    import capo_agent_registry_control.types.subdomain


class AssociatePublisherRequest(TypedDict, closed=True):
    record_arn: (
        "capo_agent_registry_control.types.registry_record_arn.RegistryRecordArn"
    )
    """<p>The Amazon Resource Name (ARN) of the registry record to associate with the publisher. The registry record must be <code>APPROVED</code>.</p>"""
    publisher_arn: "capo_agent_registry_control.types.publisher_identifier_arn.PublisherIdentifierArn"
    """<p>The Amazon Resource Name (ARN) of the publisher to associate the registry record with. The publisher must be <code>ACTIVE</code>.</p>"""
    subdomain: NotRequired["capo_agent_registry_control.types.subdomain.Subdomain"]
    """<p>An optional Domain Name System (DNS) label to place in front of the publisher's domain in the public identifier. For example, <code>agents</code> with the domain <code>example.com</code> produces the authority <code>agents.example.com</code>. If you omit it, the public identifier uses the publisher's domain. The label can contain letters, digits, and hyphens, can't start or end with a hyphen, and can be up to 63 characters long.</p>"""
    categories: NotRequired[
        "capo_agent_registry_control.types.category_list.CategoryList"
    ]
    """<p>An optional ordered list of categories to include in the public identifier, after the domain. You can specify up to 8 categories. Each category can be up to 64 characters long and can contain lowercase letters, digits, periods (.), underscores (_), and hyphens (-).</p>"""
    client_token: NotRequired[
        "capo_agent_registry_control.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, the service returns the original association instead of creating a new one.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AssociatePublisherRequest) -> dict:
    out: dict = {}
    out["recordArn"] = value["record_arn"]
    out["publisherArn"] = value["publisher_arn"]
    if "subdomain" in value:
        out["subdomain"] = value["subdomain"]
    if "categories" in value:
        import capo_agent_registry_control.types.category_list

        out["categories"] = (
            capo_agent_registry_control.types.category_list.serialize_json(
                value["categories"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> AssociatePublisherRequest:
    out: AssociatePublisherRequest = {}  # type: ignore[typeddict-item]
    if data.get("recordArn") is not None:
        out["record_arn"] = data["recordArn"]
    else:
        out["record_arn"] = ""
    if data.get("publisherArn") is not None:
        out["publisher_arn"] = data["publisherArn"]
    else:
        out["publisher_arn"] = ""
    if data.get("subdomain") is not None:
        out["subdomain"] = data["subdomain"]
    if data.get("categories") is not None:
        import capo_agent_registry_control.types.category_list

        out["categories"] = (
            capo_agent_registry_control.types.category_list.deserialize_json(
                data["categories"]
            )
        )
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
