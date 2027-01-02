"""Generated from Smithy shape ``com.amazonaws.signer#SignedObject``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_signer.types.s3_signed_object


class SignedObject(TypedDict, closed=True):
    s3: NotRequired["capo_signer.types.s3_signed_object.S3SignedObject"]
    """<p>The <code>S3SignedObject</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SignedObject:
    out: SignedObject = {}  # type: ignore[typeddict-item]
    if data.get("s3") is not None:
        import capo_signer.types.s3_signed_object

        out["s3"] = capo_signer.types.s3_signed_object._deserialize_json(data["s3"])
    return out
