"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#TrustCenterControl``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.non_empty_string
    import capo_marketplace_discovery.types.trust_center_control_domain_list


class TrustCenterControl(TypedDict, closed=True):
    name: "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    """<p>The name of the control.</p>"""
    description: NotRequired["str"]
    """<p>A description of the control.</p>"""
    domains: "capo_marketplace_discovery.types.trust_center_control_domain_list.TrustCenterControlDomainList"
    """<p>The trust center domains to which the control applies.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TrustCenterControl) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_marketplace_discovery.types.trust_center_control_domain_list

    out["domains"] = (
        capo_marketplace_discovery.types.trust_center_control_domain_list.serialize_json(
            value["domains"]
        )
    )
    return out


def deserialize_json(data: dict) -> TrustCenterControl:
    out: TrustCenterControl = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("domains") is not None:
        import capo_marketplace_discovery.types.trust_center_control_domain_list

        out["domains"] = (
            capo_marketplace_discovery.types.trust_center_control_domain_list.deserialize_json(
                data["domains"]
            )
        )
    else:
        out["domains"] = []
    return out
