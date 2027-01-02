"""Generated from Smithy shape ``com.amazonaws.lambdamicrovms#TerminateMicrovmRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda_microvms.types.microvm_identifier


class TerminateMicrovmRequest(TypedDict, closed=True):
    microvm_identifier: (
        "capo_lambda_microvms.types.microvm_identifier.MicrovmIdentifier"
    )
    """<p>The ID of the MicroVM to terminate.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TerminateMicrovmRequest) -> dict:
    out: dict = {}
    return out
