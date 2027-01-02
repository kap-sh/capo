"""Generated from Smithy shape ``com.amazonaws.batch#DescribeSchedulingPoliciesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.string_list


class DescribeSchedulingPoliciesRequest(TypedDict, closed=True):
    arns: NotRequired["capo_batch.types.string_list.StringList"]
    """<p>A list of up to 100 scheduling policy Amazon Resource Name (ARN) entries.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeSchedulingPoliciesRequest) -> dict:
    out: dict = {}
    if "arns" in value:
        import capo_batch.types.string_list

        out["arns"] = capo_batch.types.string_list._serialize_json(value["arns"])
    return out
