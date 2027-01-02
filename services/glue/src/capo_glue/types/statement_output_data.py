"""Generated from Smithy shape ``com.amazonaws.glue#StatementOutputData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.generic_string


class StatementOutputData(TypedDict, closed=True):
    text_plain: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>The code execution output in text format.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StatementOutputData:
    out: StatementOutputData = {}  # type: ignore[typeddict-item]
    if data.get("TextPlain") is not None:
        out["text_plain"] = data["TextPlain"]
    return out
