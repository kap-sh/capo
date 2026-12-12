"""Generated from Smithy shape ``com.amazonaws.omics#RunLogLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.engine_log_stream
    import capo_omics.types.manifest_log_stream
    import capo_omics.types.run_log_stream


class RunLogLocation(TypedDict, closed=True):
    engine_log_stream: NotRequired["capo_omics.types.engine_log_stream.EngineLogStream"]
    """<p>The log stream ARN for the engine log.</p>"""
    run_log_stream: NotRequired["capo_omics.types.run_log_stream.RunLogStream"]
    """<p>The log stream ARN for the run log.</p>"""
    manifest_log_stream: NotRequired[
        "capo_omics.types.manifest_log_stream.ManifestLogStream"
    ]
    """<p>The log stream ARN for the run manifest. This value is usually available within seconds after <code>GetRun</code> returns <code>COMPLETED</code>, <code>FAILED</code>, or <code>CANCELLED</code>, and almost always within 2 minutes. If you need the value, call <code>GetRun</code> again with backoff and a time limit, such as 5 minutes. A run might end without a value, for example, when its log level is <code>OFF</code>. Runs that ended before this field was available have no value.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RunLogLocation) -> dict:
    out: dict = {}
    if "engine_log_stream" in value:
        out["engineLogStream"] = value["engine_log_stream"]
    if "run_log_stream" in value:
        out["runLogStream"] = value["run_log_stream"]
    if "manifest_log_stream" in value:
        out["manifestLogStream"] = value["manifest_log_stream"]
    return out


def deserialize_json(data: dict) -> RunLogLocation:
    out: RunLogLocation = {}  # type: ignore[typeddict-item]
    if data.get("engineLogStream") is not None:
        out["engine_log_stream"] = data["engineLogStream"]
    if data.get("runLogStream") is not None:
        out["run_log_stream"] = data["runLogStream"]
    if data.get("manifestLogStream") is not None:
        out["manifest_log_stream"] = data["manifestLogStream"]
    return out
