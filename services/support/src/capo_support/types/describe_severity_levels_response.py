"""Generated from Smithy shape ``com.amazonaws.support#DescribeSeverityLevelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support.types.severity_levels_list


class DescribeSeverityLevelsResponse(TypedDict, closed=True):
    severity_levels: NotRequired[
        "capo_support.types.severity_levels_list.SeverityLevelsList"
    ]
    """<p>The available severity levels for the support case. Available severity levels are defined by your service level agreement with Amazon Web Services.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeSeverityLevelsResponse:
    out: DescribeSeverityLevelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("severityLevels") is not None:
        import capo_support.types.severity_levels_list

        out["severity_levels"] = (
            capo_support.types.severity_levels_list._deserialize_aws_json_1_1(
                data["severityLevels"]
            )
        )
    return out
