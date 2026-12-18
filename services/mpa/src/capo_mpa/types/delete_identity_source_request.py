"""Generated from Smithy shape ``com.amazonaws.mpa#DeleteIdentitySourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mpa.types.string


class DeleteIdentitySourceRequest(TypedDict, closed=True):
    identity_source_arn: "capo_mpa.types.string.String"
    """<p>Amazon Resource Name (ARN) for identity source.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteIdentitySourceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteIdentitySourceRequest:
    out: DeleteIdentitySourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("IdentitySourceArn") is not None:
        out["identity_source_arn"] = data["IdentitySourceArn"]
    else:
        out["identity_source_arn"] = ""
    return out
