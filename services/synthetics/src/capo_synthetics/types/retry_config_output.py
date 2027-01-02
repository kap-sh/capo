"""Generated from Smithy shape ``com.amazonaws.synthetics#RetryConfigOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.max_retries


class RetryConfigOutput(TypedDict, closed=True):
    max_retries: NotRequired["capo_synthetics.types.max_retries.MaxRetries"]
    """<p>The maximum number of retries. The value must be less than or equal to 2.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RetryConfigOutput:
    out: RetryConfigOutput = {}  # type: ignore[typeddict-item]
    if data.get("MaxRetries") is not None:
        out["max_retries"] = data["MaxRetries"]
    return out
