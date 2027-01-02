"""Generated from Smithy shape ``com.amazonaws.guardduty#IncrementalScanDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.non_empty_string


class IncrementalScanDetails(TypedDict, closed=True):
    baseline_resource_arn: NotRequired[
        "capo_guardduty.types.non_empty_string.NonEmptyString"
    ]
    """<p>Amazon Resource Name (ARN) of the baseline resource used for incremental scanning. The scan will only process changes since this baseline resource was created.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IncrementalScanDetails) -> dict:
    out: dict = {}
    if "baseline_resource_arn" in value:
        out["baselineResourceArn"] = value["baseline_resource_arn"]
    return out


def _deserialize_json(data: dict) -> IncrementalScanDetails:
    out: IncrementalScanDetails = {}  # type: ignore[typeddict-item]
    if data.get("baselineResourceArn") is not None:
        out["baseline_resource_arn"] = data["baselineResourceArn"]
    return out
