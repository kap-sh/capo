"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#CheckNoNewAccessResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_accessanalyzer.types.check_no_new_access_result
    import capo_accessanalyzer.types.reason_summary_list


class CheckNoNewAccessResponse(TypedDict, closed=True):
    result: NotRequired[
        "capo_accessanalyzer.types.check_no_new_access_result.CheckNoNewAccessResult"
    ]
    """<p>The result of the check for new access. If the result is <code>PASS</code>, no new access is allowed by the updated policy. If the result is <code>FAIL</code>, the updated policy might allow new access.</p>"""
    message: NotRequired["str"]
    """<p>The message indicating whether the updated policy allows new access.</p>"""
    reasons: NotRequired[
        "capo_accessanalyzer.types.reason_summary_list.ReasonSummaryList"
    ]
    """<p>A description of the reasoning of the result.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CheckNoNewAccessResponse:
    out: CheckNoNewAccessResponse = {}  # type: ignore[typeddict-item]
    if data.get("result") is not None:
        out["result"] = data["result"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("reasons") is not None:
        import capo_accessanalyzer.types.reason_summary_list

        out["reasons"] = (
            capo_accessanalyzer.types.reason_summary_list._deserialize_json(
                data["reasons"]
            )
        )
    return out
