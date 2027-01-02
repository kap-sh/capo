"""Generated from Smithy shape ``com.amazonaws.ec2#ExternalAuthorityConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.ipam_scope_external_authority_type
    import capo_ec2.types.string


class ExternalAuthorityConfiguration(TypedDict, closed=True):
    type: NotRequired[
        "capo_ec2.types.ipam_scope_external_authority_type.IpamScopeExternalAuthorityType"
    ]
    """<p>The type of external authority.</p>"""
    external_resource_identifier: NotRequired["capo_ec2.types.string.String"]
    """<p>The identifier for the external resource managing this scope. For Infoblox integrations, this is the Infoblox resource identifier in the format <code><version>.identity.account.<entity_realm>.<entity_id></code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ExternalAuthorityConfiguration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "type" in value:
        import capo_ec2.types.ipam_scope_external_authority_type

        capo_ec2.types.ipam_scope_external_authority_type._serialize_ec2_query(
            value["type"], pairs, f"{key_prefix}Type"
        )
    if "external_resource_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}ExternalResourceIdentifier",
                str(value["external_resource_identifier"]),
            )
        )
