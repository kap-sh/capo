"""Generated from Smithy shape ``com.amazonaws.bedrock#TrustedAccessProgramProviderHandoff``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.timestamp
    import capo_bedrock.types.trusted_access_program_application_token
    import capo_bedrock.types.trusted_access_program_url


class TrustedAccessProgramProviderHandoff(TypedDict, closed=True):
    enrollment_url: NotRequired[
        "capo_bedrock.types.trusted_access_program_url.TrustedAccessProgramUrl"
    ]
    """<p>Provider intake URL. When present, open it and paste the complete application token into the provider's token field. Omitted when the provider receives the application token through a separate integration.</p>"""
    application_token: "capo_bedrock.types.trusted_access_program_application_token.TrustedAccessProgramApplicationToken"
    """<p>Opaque token binding the application to the authenticated customer, requested program, and scope.</p>"""
    application_token_expires_at: "capo_bedrock.types.timestamp.Timestamp"
    """<p>Deadline for the provider to accept the application context. Start another application handoff if the token expires before acceptance.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TrustedAccessProgramProviderHandoff) -> dict:
    out: dict = {}
    if "enrollment_url" in value:
        out["enrollmentUrl"] = value["enrollment_url"]
    out["applicationToken"] = value["application_token"]
    import capo_bedrock.types.timestamp

    out["applicationTokenExpiresAt"] = capo_bedrock.types.timestamp.serialize_json(
        value["application_token_expires_at"]
    )
    return out


def deserialize_json(data: dict) -> TrustedAccessProgramProviderHandoff:
    out: TrustedAccessProgramProviderHandoff = {}  # type: ignore[typeddict-item]
    if data.get("enrollmentUrl") is not None:
        out["enrollment_url"] = data["enrollmentUrl"]
    if data.get("applicationToken") is not None:
        out["application_token"] = data["applicationToken"]
    else:
        out["application_token"] = ""
    if data.get("applicationTokenExpiresAt") is not None:
        import capo_bedrock.types.timestamp

        out["application_token_expires_at"] = (
            capo_bedrock.types.timestamp.deserialize_json(
                data["applicationTokenExpiresAt"]
            )
        )
    else:
        import datetime

        out["application_token_expires_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out


def redact_sensitive(value: TrustedAccessProgramProviderHandoff) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "application_token" in value:
        out["application_token"] = "*** Sensitive Data Redacted ***"
    return out
