"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#FindingSourceDetail``."""

from typing_extensions import NotRequired, TypedDict


class FindingSourceDetail(TypedDict, closed=True):
    access_point_arn: NotRequired["str"]
    """<p>The ARN of the access point that generated the finding. The ARN format depends on whether the ARN represents an access point or a multi-region access point.</p>"""
    access_point_account: NotRequired["str"]
    """<p>The account of the cross-account access point that generated the finding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FindingSourceDetail:
    out: FindingSourceDetail = {}  # type: ignore[typeddict-item]
    if data.get("accessPointArn") is not None:
        out["access_point_arn"] = data["accessPointArn"]
    if data.get("accessPointAccount") is not None:
        out["access_point_account"] = data["accessPointAccount"]
    return out
