"""Generated from Smithy shape ``com.amazonaws.appconfigdata#InvalidParameterDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfigdata.types.invalid_parameter_problem


class InvalidParameterDetail(TypedDict, closed=True):
    problem: NotRequired[
        "capo_appconfigdata.types.invalid_parameter_problem.InvalidParameterProblem"
    ]
    """<p>The reason the parameter is invalid.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvalidParameterDetail:
    out: InvalidParameterDetail = {}  # type: ignore[typeddict-item]
    if data.get("Problem") is not None:
        out["problem"] = data["Problem"]
    return out
