"""Generated from Smithy shape ``com.amazonaws.mpa#GetIdentitySourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mpa.types.identity_source_parameters_for_get
    import capo_mpa.types.identity_source_status
    import capo_mpa.types.identity_source_status_code
    import capo_mpa.types.identity_source_type
    import capo_mpa.types.iso_timestamp
    import capo_mpa.types.string


class GetIdentitySourceResponse(TypedDict, closed=True):
    identity_source_type: NotRequired[
        "capo_mpa.types.identity_source_type.IdentitySourceType"
    ]
    """<p>The type of resource that provided identities to the identity source. For example, an IAM Identity Center instance.</p>"""
    identity_source_parameters: NotRequired[
        "capo_mpa.types.identity_source_parameters_for_get.IdentitySourceParametersForGet"
    ]
    """<p>A <code> IdentitySourceParameters</code> object. Contains details for the resource that provides identities to the identity source. For example, an IAM Identity Center instance.</p>"""
    identity_source_arn: NotRequired["capo_mpa.types.string.String"]
    """<p>Amazon Resource Name (ARN) for the identity source.</p>"""
    creation_time: NotRequired["capo_mpa.types.iso_timestamp.IsoTimestamp"]
    """<p>Timestamp when the identity source was created.</p>"""
    status: NotRequired["capo_mpa.types.identity_source_status.IdentitySourceStatus"]
    """<p>Status for the identity source. For example, if the identity source is <code>ACTIVE</code>.</p>"""
    status_code: NotRequired[
        "capo_mpa.types.identity_source_status_code.IdentitySourceStatusCode"
    ]
    """<p>Status code of the identity source.</p>"""
    status_message: NotRequired["capo_mpa.types.string.String"]
    """<p>Message describing the status for the identity source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetIdentitySourceResponse:
    out: GetIdentitySourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("IdentitySourceType") is not None:
        import capo_mpa.types.identity_source_type

        out["identity_source_type"] = (
            capo_mpa.types.identity_source_type._deserialize_json(
                data["IdentitySourceType"]
            )
        )
    if data.get("IdentitySourceParameters") is not None:
        import capo_mpa.types.identity_source_parameters_for_get

        out["identity_source_parameters"] = (
            capo_mpa.types.identity_source_parameters_for_get._deserialize_json(
                data["IdentitySourceParameters"]
            )
        )
    if data.get("IdentitySourceArn") is not None:
        out["identity_source_arn"] = data["IdentitySourceArn"]
    if data.get("CreationTime") is not None:
        import capo_mpa.types.iso_timestamp

        out["creation_time"] = capo_mpa.types.iso_timestamp._deserialize_json(
            data["CreationTime"]
        )
    if data.get("Status") is not None:
        import capo_mpa.types.identity_source_status

        out["status"] = capo_mpa.types.identity_source_status._deserialize_json(
            data["Status"]
        )
    if data.get("StatusCode") is not None:
        import capo_mpa.types.identity_source_status_code

        out["status_code"] = (
            capo_mpa.types.identity_source_status_code._deserialize_json(
                data["StatusCode"]
            )
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    return out
