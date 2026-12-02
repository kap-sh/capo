"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DomainAssociationAccountSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.custom_domain_name
    import capo_amplifygen3.types.domain_association_status
    import capo_amplifygen3.types.routing


class DomainAssociationAccountSummary(TypedDict, closed=True):
    domain_name: "capo_amplifygen3.types.custom_domain_name.CustomDomainName"
    """<p>The fully qualified domain name.</p>"""
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    domain_status: (
        "capo_amplifygen3.types.domain_association_status.DomainAssociationStatus"
    )
    """<p>The status of the domain association.</p>"""
    routing: "capo_amplifygen3.types.routing.Routing"
    """<p>The routing configuration for the domain.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DomainAssociationAccountSummary) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    out["AppName"] = value["app_name"]
    import capo_amplifygen3.types.domain_association_status

    out["DomainStatus"] = (
        capo_amplifygen3.types.domain_association_status.serialize_json(
            value["domain_status"]
        )
    )
    import capo_amplifygen3.types.routing

    out["Routing"] = capo_amplifygen3.types.routing.serialize_json(value["routing"])
    return out


def deserialize_json(data: dict) -> DomainAssociationAccountSummary:
    out: DomainAssociationAccountSummary = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("DomainStatus") is not None:
        import capo_amplifygen3.types.domain_association_status

        out["domain_status"] = (
            capo_amplifygen3.types.domain_association_status.deserialize_json(
                data["DomainStatus"]
            )
        )
    else:
        import typing

        out["domain_status"] = typing.cast(
            "capo_amplifygen3.types.domain_association_status.DomainAssociationStatus",
            "",
        )
    if data.get("Routing") is not None:
        import capo_amplifygen3.types.routing

        out["routing"] = capo_amplifygen3.types.routing.deserialize_json(
            data["Routing"]
        )
    else:
        out["routing"] = {"$unknown": {"name": ""}}
    return out
