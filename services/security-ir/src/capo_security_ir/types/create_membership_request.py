"""Generated from Smithy shape ``com.amazonaws.securityir#CreateMembershipRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_security_ir.types.incident_response_team
    import capo_security_ir.types.membership_name
    import capo_security_ir.types.opt_in_features
    import capo_security_ir.types.tag_map


class CreateMembershipRequest(TypedDict, closed=True):
    client_token: NotRequired["str"]
    """<note> <p>The <code>clientToken</code> field is an idempotency key used to ensure that repeated attempts for a single action will be ignored by the server during retries. A caller supplied unique ID (typically a UUID) should be provided. </p> </note>"""
    membership_name: "capo_security_ir.types.membership_name.MembershipName"
    """<p>Required element used in combination with CreateMembership to create a name for the membership.</p>"""
    incident_response_team: (
        "capo_security_ir.types.incident_response_team.IncidentResponseTeam"
    )
    """<p>Required element used in combination with CreateMembership to add customer incident response team members and trusted partners to the membership. </p>"""
    opt_in_features: NotRequired["capo_security_ir.types.opt_in_features.OptInFeatures"]
    """<p>A list of optional features to enable for the membership. These features provide additional capabilities beyond the standard membership functionality.</p>"""
    tags: NotRequired["capo_security_ir.types.tag_map.TagMap"]
    """<p>Optional element for customer configured tags.</p>"""
    cover_entire_organization: NotRequired["bool"]
    """<p>The <code>coverEntireOrganization</code> parameter is a boolean flag that determines whether the membership should be applied to the entire Amazon Web Services Organization. When set to true, the membership will be created for all accounts within the organization. When set to false, the membership will only be created for specified accounts. </p> <p>This parameter is optional. If not specified, the default value is false.</p> <ul> <li> <p>If set to <i>true</i>: The membership will automatically include all existing and future accounts in the Amazon Web Services Organization. </p> </li> <li> <p>If set to <i>false</i>: The membership will only apply to explicitly specified accounts. </p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateMembershipRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["membershipName"] = value["membership_name"]
    import capo_security_ir.types.incident_response_team

    out["incidentResponseTeam"] = (
        capo_security_ir.types.incident_response_team._serialize_json(
            value["incident_response_team"]
        )
    )
    if "opt_in_features" in value:
        import capo_security_ir.types.opt_in_features

        out["optInFeatures"] = capo_security_ir.types.opt_in_features._serialize_json(
            value["opt_in_features"]
        )
    if "tags" in value:
        import capo_security_ir.types.tag_map

        out["tags"] = capo_security_ir.types.tag_map._serialize_json(value["tags"])
    if "cover_entire_organization" in value:
        out["coverEntireOrganization"] = value["cover_entire_organization"]
    return out


def _redact_sensitive(value: CreateMembershipRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "membership_name" in value:
        out["membership_name"] = "*** Sensitive Data Redacted ***"
    if "incident_response_team" in value:
        import capo_security_ir.types.incident_response_team

        out["incident_response_team"] = (
            capo_security_ir.types.incident_response_team._redact_sensitive(
                value["incident_response_team"]
            )
        )
    return out
