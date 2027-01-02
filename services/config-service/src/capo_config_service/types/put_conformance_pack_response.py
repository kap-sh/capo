"""Generated from Smithy shape ``com.amazonaws.configservice#PutConformancePackResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.conformance_pack_arn


class PutConformancePackResponse(TypedDict, closed=True):
    conformance_pack_arn: NotRequired[
        "capo_config_service.types.conformance_pack_arn.ConformancePackArn"
    ]
    """<p>ARN of the conformance pack.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutConformancePackResponse:
    out: PutConformancePackResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConformancePackArn") is not None:
        out["conformance_pack_arn"] = data["ConformancePackArn"]
    return out
