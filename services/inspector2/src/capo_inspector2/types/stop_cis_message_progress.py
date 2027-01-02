"""Generated from Smithy shape ``com.amazonaws.inspector2#StopCisMessageProgress``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.check_count


class StopCisMessageProgress(TypedDict, closed=True):
    total_checks: "capo_inspector2.types.check_count.CheckCount"
    """<p>The progress' total checks.</p>"""
    successful_checks: "capo_inspector2.types.check_count.CheckCount"
    """<p>The progress' successful checks.</p>"""
    failed_checks: "capo_inspector2.types.check_count.CheckCount"
    """<p>The progress' failed checks.</p>"""
    not_evaluated_checks: "capo_inspector2.types.check_count.CheckCount"
    """<p>The progress' not evaluated checks.</p>"""
    unknown_checks: "capo_inspector2.types.check_count.CheckCount"
    """<p>The progress' unknown checks.</p>"""
    not_applicable_checks: "capo_inspector2.types.check_count.CheckCount"
    """<p>The progress' not applicable checks.</p>"""
    informational_checks: "capo_inspector2.types.check_count.CheckCount"
    """<p>The progress' informational checks.</p>"""
    error_checks: "capo_inspector2.types.check_count.CheckCount"
    """<p>The progress' error checks.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StopCisMessageProgress) -> dict:
    out: dict = {}
    out["totalChecks"] = value.get("total_checks", 0)
    out["successfulChecks"] = value.get("successful_checks", 0)
    out["failedChecks"] = value.get("failed_checks", 0)
    out["notEvaluatedChecks"] = value.get("not_evaluated_checks", 0)
    out["unknownChecks"] = value.get("unknown_checks", 0)
    out["notApplicableChecks"] = value.get("not_applicable_checks", 0)
    out["informationalChecks"] = value.get("informational_checks", 0)
    out["errorChecks"] = value.get("error_checks", 0)
    return out
