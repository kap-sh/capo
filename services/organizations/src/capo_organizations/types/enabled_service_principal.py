"""Generated from Smithy shape ``com.amazonaws.organizations#EnabledServicePrincipal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.service_principal
    import capo_organizations.types.timestamp


class EnabledServicePrincipal(TypedDict, closed=True):
    service_principal: NotRequired[
        "capo_organizations.types.service_principal.ServicePrincipal"
    ]
    """<p>The name of the service principal. This is typically in the form of a URL, such as: <code> <i>servicename</i>.amazonaws.com</code>.</p>"""
    date_enabled: NotRequired["capo_organizations.types.timestamp.Timestamp"]
    """<p>The date that the service principal was enabled for integration with Organizations.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EnabledServicePrincipal:
    out: EnabledServicePrincipal = {}  # type: ignore[typeddict-item]
    if data.get("ServicePrincipal") is not None:
        out["service_principal"] = data["ServicePrincipal"]
    if data.get("DateEnabled") is not None:
        import capo_organizations.types.timestamp

        out["date_enabled"] = (
            capo_organizations.types.timestamp._deserialize_aws_json_1_1(
                data["DateEnabled"]
            )
        )
    return out
