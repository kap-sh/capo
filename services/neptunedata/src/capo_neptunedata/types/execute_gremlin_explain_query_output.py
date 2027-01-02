"""Generated from Smithy shape ``com.amazonaws.neptunedata#ExecuteGremlinExplainQueryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.report_as_text


class ExecuteGremlinExplainQueryOutput(TypedDict, closed=True):
    output: NotRequired["capo_neptunedata.types.report_as_text.ReportAsText"]
    """<p>A text blob containing the Gremlin explain result, as described in <a href="https://docs.aws.amazon.com/neptune/latest/userguide/gremlin-traversal-tuning.html">Tuning Gremlin queries</a>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExecuteGremlinExplainQueryOutput:
    out: ExecuteGremlinExplainQueryOutput = {}  # type: ignore[typeddict-item]
    if data.get("output") is not None:
        import capo_neptunedata.types.report_as_text

        out["output"] = capo_neptunedata.types.report_as_text._deserialize_json(
            data["output"]
        )
    return out
