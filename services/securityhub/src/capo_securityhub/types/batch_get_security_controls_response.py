"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchGetSecurityControlsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.security_controls
    import capo_securityhub.types.unprocessed_security_controls


class BatchGetSecurityControlsResponse(TypedDict, closed=True):
    security_controls: NotRequired[
        "capo_securityhub.types.security_controls.SecurityControls"
    ]
    """<p> An array that returns the identifier, Amazon Resource Name (ARN), and other details about a security control. The same information is returned whether the request includes <code>SecurityControlId</code> or <code>SecurityControlArn</code>. </p>"""
    unprocessed_ids: NotRequired[
        "capo_securityhub.types.unprocessed_security_controls.UnprocessedSecurityControls"
    ]
    """<p> A security control (identified with <code>SecurityControlId</code>, <code>SecurityControlArn</code>, or a mix of both parameters) for which details cannot be returned. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetSecurityControlsResponse:
    out: BatchGetSecurityControlsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SecurityControls") is not None:
        import capo_securityhub.types.security_controls

        out["security_controls"] = (
            capo_securityhub.types.security_controls._deserialize_json(
                data["SecurityControls"]
            )
        )
    if data.get("UnprocessedIds") is not None:
        import capo_securityhub.types.unprocessed_security_controls

        out["unprocessed_ids"] = (
            capo_securityhub.types.unprocessed_security_controls._deserialize_json(
                data["UnprocessedIds"]
            )
        )
    return out
