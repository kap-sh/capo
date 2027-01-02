"""Generated from Smithy shape ``com.amazonaws.macie2#PutFindingsPublicationConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string
    import capo_macie2.types.security_hub_configuration


class PutFindingsPublicationConfigurationRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_macie2.types.__string.__string"]
    """<p>A unique, case-sensitive token that you provide to ensure the idempotency of the request.</p>"""
    security_hub_configuration: NotRequired[
        "capo_macie2.types.security_hub_configuration.SecurityHubConfiguration"
    ]
    """<p>The configuration settings that determine which findings to publish to Security Hub.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutFindingsPublicationConfigurationRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "security_hub_configuration" in value:
        import capo_macie2.types.security_hub_configuration

        out["securityHubConfiguration"] = (
            capo_macie2.types.security_hub_configuration._serialize_json(
                value["security_hub_configuration"]
            )
        )
    return out
