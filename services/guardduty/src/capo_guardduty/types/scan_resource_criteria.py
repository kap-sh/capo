"""Generated from Smithy shape ``com.amazonaws.guardduty#ScanResourceCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.scan_criterion


class ScanResourceCriteria(TypedDict, closed=True):
    include: NotRequired["capo_guardduty.types.scan_criterion.ScanCriterion"]
    """<p>Represents condition that when matched will allow a malware scan for a certain resource.</p>"""
    exclude: NotRequired["capo_guardduty.types.scan_criterion.ScanCriterion"]
    """<p>Represents condition that when matched will prevent a malware scan for a certain resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ScanResourceCriteria) -> dict:
    out: dict = {}
    if "include" in value:
        import capo_guardduty.types.scan_criterion

        out["include"] = capo_guardduty.types.scan_criterion._serialize_json(
            value["include"]
        )
    if "exclude" in value:
        import capo_guardduty.types.scan_criterion

        out["exclude"] = capo_guardduty.types.scan_criterion._serialize_json(
            value["exclude"]
        )
    return out


def _deserialize_json(data: dict) -> ScanResourceCriteria:
    out: ScanResourceCriteria = {}  # type: ignore[typeddict-item]
    if data.get("include") is not None:
        import capo_guardduty.types.scan_criterion

        out["include"] = capo_guardduty.types.scan_criterion._deserialize_json(
            data["include"]
        )
    if data.get("exclude") is not None:
        import capo_guardduty.types.scan_criterion

        out["exclude"] = capo_guardduty.types.scan_criterion._deserialize_json(
            data["exclude"]
        )
    return out
