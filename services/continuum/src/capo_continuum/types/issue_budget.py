"""Generated from Smithy shape ``com.amazonaws.continuum#IssueBudget``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.max_issues_per_scan


class IssueBudget(TypedDict, closed=True):
    max_issues_per_scan: "capo_continuum.types.max_issues_per_scan.MaxIssuesPerScan"
    """<p>Maximum new issues per scan, 1 to 1000. 0 removes the cap.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IssueBudget) -> dict:
    out: dict = {}
    out["maxIssuesPerScan"] = value["max_issues_per_scan"]
    return out


def _deserialize_json(data: dict) -> IssueBudget:
    out: IssueBudget = {}  # type: ignore[typeddict-item]
    if data.get("maxIssuesPerScan") is not None:
        out["max_issues_per_scan"] = data["maxIssuesPerScan"]
    else:
        out["max_issues_per_scan"] = 0
    return out
