"""Generated from Smithy shape ``com.amazonaws.mpa#CreateIdentitySourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mpa.types.identity_source_type
    import capo_mpa.types.iso_timestamp
    import capo_mpa.types.string


class CreateIdentitySourceResponse(TypedDict, closed=True):
    identity_source_type: NotRequired[
        "capo_mpa.types.identity_source_type.IdentitySourceType"
    ]
    """<p>The type of resource that provided identities to the identity source. For example, an IAM Identity Center instance.</p>"""
    identity_source_arn: NotRequired["capo_mpa.types.string.String"]
    """<p>Amazon Resource Name (ARN) for the identity source that was created.</p>"""
    creation_time: NotRequired["capo_mpa.types.iso_timestamp.IsoTimestamp"]
    """<p>Timestamp when the identity source was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateIdentitySourceResponse:
    out: CreateIdentitySourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("IdentitySourceType") is not None:
        import capo_mpa.types.identity_source_type

        out["identity_source_type"] = (
            capo_mpa.types.identity_source_type._deserialize_json(
                data["IdentitySourceType"]
            )
        )
    if data.get("IdentitySourceArn") is not None:
        out["identity_source_arn"] = data["IdentitySourceArn"]
    if data.get("CreationTime") is not None:
        import capo_mpa.types.iso_timestamp

        out["creation_time"] = capo_mpa.types.iso_timestamp._deserialize_json(
            data["CreationTime"]
        )
    return out
