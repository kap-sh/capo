"""Generated from Smithy shape ``com.amazonaws.lambda#AccountUsage``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.long


class AccountUsage(TypedDict, closed=True):
    total_code_size: "capo_lambda.types.long.Long"
    """<p>The amount of storage space, in bytes, that's being used by deployment packages and layer archives.</p>"""
    function_count: "capo_lambda.types.long.Long"
    """<p>The number of Lambda functions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountUsage:
    out: AccountUsage = {}  # type: ignore[typeddict-item]
    if data.get("TotalCodeSize") is not None:
        out["total_code_size"] = data["TotalCodeSize"]
    else:
        out["total_code_size"] = 0
    if data.get("FunctionCount") is not None:
        out["function_count"] = data["FunctionCount"]
    else:
        out["function_count"] = 0
    return out
