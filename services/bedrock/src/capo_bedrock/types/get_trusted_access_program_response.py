"""Generated from Smithy shape ``com.amazonaws.bedrock#GetTrustedAccessProgramResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_bedrock.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock.types.branded_name
    import capo_bedrock.types.timestamp
    import capo_bedrock.types.trusted_access_program_id
    import capo_bedrock.types.trusted_access_program_name
    import capo_bedrock.types.trusted_access_program_opt_in
    import capo_bedrock.types.trusted_access_program_scope
    import capo_bedrock.types.trusted_access_program_status
    import capo_bedrock.types.trusted_access_program_url
    import capo_bedrock.types.trusted_access_resolution_context


class GetTrustedAccessProgramResponse(TypedDict, closed=True):
    program_id: "capo_bedrock.types.trusted_access_program_id.TrustedAccessProgramId"
    """<p>Identifier of the trusted access program.</p>"""
    name: "capo_bedrock.types.trusted_access_program_name.TrustedAccessProgramName"
    """<p>Display name of the program.</p>"""
    description: "str"
    """<p>Description of the program and its effects on model access or data handling.</p>"""
    provider_name: "capo_bedrock.types.branded_name.BrandedName"
    """<p>Name of the model provider offering the program.</p>"""
    details_url: "capo_bedrock.types.trusted_access_program_url.TrustedAccessProgramUrl"
    """<p>URL with program details, terms, and instructions for obtaining access.</p>"""
    enrollment_url: NotRequired[
        "capo_bedrock.types.trusted_access_program_url.TrustedAccessProgramUrl"
    ]
    """<p>Provider application intake URL. Omitted when the program has no customer-facing intake URL.</p>"""
    status: (
        "capo_bedrock.types.trusted_access_program_status.TrustedAccessProgramStatus"
    )
    """<p>Participation status resolved for the account and optional project context.</p>"""
    status_reason: NotRequired["str"]
    """<p>Nonempty explanation for requestable or revoked status. Omitted for other statuses.</p>"""
    source: "capo_bedrock.types.trusted_access_program_scope.TrustedAccessProgramScope"
    """<p>Scope deciding the status. This can differ from the scope supplying the resolved opt-in preference and enrollment timestamps.</p>"""
    eligibility_scope: NotRequired[
        "capo_bedrock.types.trusted_access_program_scope.TrustedAccessProgramScope"
    ]
    """<p>Scope supplying the applicable approval or most-specific revocation. Omitted when no approval or revocation applies.</p>"""
    resolved_for: "capo_bedrock.types.trusted_access_resolution_context.TrustedAccessResolutionContext"
    """<p>Account and optional project context for which participation was resolved.</p>"""
    opt_in: "capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn"
    """<p>Resolved customer preference, preserved independently of eligibility, including while revoked.</p>"""
    updated_at: NotRequired["capo_bedrock.types.timestamp.Timestamp"]
    """<p>Last change to the enrollment supplying the resolved opt-in. Present for enabled or disabled, including while revoked; omitted for inherit.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetTrustedAccessProgramResponse) -> dict:
    out: dict = {}
    out["programId"] = value["program_id"]
    out["name"] = value["name"]
    out["description"] = value["description"]
    out["providerName"] = value["provider_name"]
    out["detailsUrl"] = value["details_url"]
    if "enrollment_url" in value:
        out["enrollmentUrl"] = value["enrollment_url"]
    import capo_bedrock.types.trusted_access_program_status

    out["status"] = capo_bedrock.types.trusted_access_program_status.serialize_json(
        value["status"]
    )
    if "status_reason" in value:
        out["statusReason"] = value["status_reason"]
    import capo_bedrock.types.trusted_access_program_scope

    out["source"] = capo_bedrock.types.trusted_access_program_scope.serialize_json(
        value["source"]
    )
    if "eligibility_scope" in value:
        import capo_bedrock.types.trusted_access_program_scope

        out["eligibilityScope"] = (
            capo_bedrock.types.trusted_access_program_scope.serialize_json(
                value["eligibility_scope"]
            )
        )
    import capo_bedrock.types.trusted_access_resolution_context

    out["resolvedFor"] = (
        capo_bedrock.types.trusted_access_resolution_context.serialize_json(
            value["resolved_for"]
        )
    )
    import capo_bedrock.types.trusted_access_program_opt_in

    out["optIn"] = capo_bedrock.types.trusted_access_program_opt_in.serialize_json(
        value["opt_in"]
    )
    if "updated_at" in value:
        import capo_bedrock.types.timestamp

        out["updatedAt"] = capo_bedrock.types.timestamp.serialize_json(
            value["updated_at"]
        )
    return out


def deserialize_json(data: dict) -> GetTrustedAccessProgramResponse:
    out: GetTrustedAccessProgramResponse = {}  # type: ignore[typeddict-item]
    if data.get("programId") is not None:
        out["program_id"] = data["programId"]
    else:
        out["program_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    else:
        out["description"] = ""
    if data.get("providerName") is not None:
        out["provider_name"] = data["providerName"]
    else:
        out["provider_name"] = ""
    if data.get("detailsUrl") is not None:
        out["details_url"] = data["detailsUrl"]
    else:
        out["details_url"] = ""
    if data.get("enrollmentUrl") is not None:
        out["enrollment_url"] = data["enrollmentUrl"]
    if data.get("status") is not None:
        import capo_bedrock.types.trusted_access_program_status

        out["status"] = (
            capo_bedrock.types.trusted_access_program_status.deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_bedrock.types.trusted_access_program_status.TrustedAccessProgramStatus",
            "",
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("source") is not None:
        import capo_bedrock.types.trusted_access_program_scope

        out["source"] = (
            capo_bedrock.types.trusted_access_program_scope.deserialize_json(
                data["source"]
            )
        )
    else:
        import typing

        out["source"] = typing.cast(
            "capo_bedrock.types.trusted_access_program_scope.TrustedAccessProgramScope",
            "",
        )
    if data.get("eligibilityScope") is not None:
        import capo_bedrock.types.trusted_access_program_scope

        out["eligibility_scope"] = (
            capo_bedrock.types.trusted_access_program_scope.deserialize_json(
                data["eligibilityScope"]
            )
        )
    if data.get("resolvedFor") is not None:
        import capo_bedrock.types.trusted_access_resolution_context

        out["resolved_for"] = (
            capo_bedrock.types.trusted_access_resolution_context.deserialize_json(
                data["resolvedFor"]
            )
        )
    else:
        raise DeserializationError(
            "GetTrustedAccessProgramResponse.resolved_for required"
        )
    if data.get("optIn") is not None:
        import capo_bedrock.types.trusted_access_program_opt_in

        out["opt_in"] = (
            capo_bedrock.types.trusted_access_program_opt_in.deserialize_json(
                data["optIn"]
            )
        )
    else:
        import typing

        out["opt_in"] = typing.cast(
            "capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn",
            "",
        )
    if data.get("updatedAt") is not None:
        import capo_bedrock.types.timestamp

        out["updated_at"] = capo_bedrock.types.timestamp.deserialize_json(
            data["updatedAt"]
        )
    return out
