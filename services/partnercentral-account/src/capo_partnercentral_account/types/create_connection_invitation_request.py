"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#CreateConnectionInvitationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.client_token
    import capo_partnercentral_account.types.connection_type
    import capo_partnercentral_account.types.email
    import capo_partnercentral_account.types.participant_identifier
    import capo_partnercentral_account.types.sensitive_unicode_string
    import capo_partnercentral_account.types.unicode_string_including_new_line


class CreateConnectionInvitationRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog identifier where the connection invitation will be created.</p>"""
    client_token: "capo_partnercentral_account.types.client_token.ClientToken"
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    connection_type: "capo_partnercentral_account.types.connection_type.ConnectionType"
    """<p>The type of connection being requested (e.g., reseller, distributor, technology partner).</p>"""
    email: "capo_partnercentral_account.types.email.Email"
    """<p>The email address of the person to send the connection invitation to.</p>"""
    message: "capo_partnercentral_account.types.unicode_string_including_new_line.UnicodeStringIncludingNewLine"
    """<p>A custom message to include with the connection invitation.</p>"""
    name: "capo_partnercentral_account.types.sensitive_unicode_string.SensitiveUnicodeString"
    """<p>The name of the person sending the connection invitation.</p>"""
    receiver_identifier: (
        "capo_partnercentral_account.types.participant_identifier.ParticipantIdentifier"
    )
    """<p>The identifier of the organization or partner to invite for connection.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateConnectionInvitationRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["ClientToken"] = value["client_token"]
    import capo_partnercentral_account.types.connection_type

    out["ConnectionType"] = (
        capo_partnercentral_account.types.connection_type._serialize_aws_json_1_0(
            value["connection_type"]
        )
    )
    out["Email"] = value["email"]
    out["Message"] = value["message"]
    out["Name"] = value["name"]
    out["ReceiverIdentifier"] = value["receiver_identifier"]
    return out


def _redact_sensitive(value: CreateConnectionInvitationRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    return out
