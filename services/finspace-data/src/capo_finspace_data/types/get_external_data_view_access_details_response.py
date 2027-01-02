"""Generated from Smithy shape ``com.amazonaws.finspacedata#GetExternalDataViewAccessDetailsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.aws_credentials
    import capo_finspace_data.types.s3_location


class GetExternalDataViewAccessDetailsResponse(TypedDict, closed=True):
    credentials: NotRequired["capo_finspace_data.types.aws_credentials.AwsCredentials"]
    """<p>The credentials required to access the external Dataview from the S3 location.</p>"""
    s3_location: NotRequired["capo_finspace_data.types.s3_location.S3Location"]
    """<p>The location where the external Dataview is stored.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetExternalDataViewAccessDetailsResponse:
    out: GetExternalDataViewAccessDetailsResponse = {}  # type: ignore[typeddict-item]
    if data.get("credentials") is not None:
        import capo_finspace_data.types.aws_credentials

        out["credentials"] = capo_finspace_data.types.aws_credentials._deserialize_json(
            data["credentials"]
        )
    if data.get("s3Location") is not None:
        import capo_finspace_data.types.s3_location

        out["s3_location"] = capo_finspace_data.types.s3_location._deserialize_json(
            data["s3Location"]
        )
    return out


def _redact_sensitive(
    value: GetExternalDataViewAccessDetailsResponse,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "credentials" in value:
        out["credentials"] = "*** Sensitive Data Redacted ***"
    return out
