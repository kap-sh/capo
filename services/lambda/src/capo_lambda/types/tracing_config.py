"""Generated from Smithy shape ``com.amazonaws.lambda#TracingConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.tracing_mode


class TracingConfig(TypedDict, closed=True):
    mode: NotRequired["capo_lambda.types.tracing_mode.TracingMode"]
    """<p>The tracing mode.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TracingConfig) -> dict:
    out: dict = {}
    if "mode" in value:
        import capo_lambda.types.tracing_mode

        out["Mode"] = capo_lambda.types.tracing_mode._serialize_json(value["mode"])
    return out
