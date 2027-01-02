"""Generated from Smithy shape ``com.amazonaws.configservice#PutOrganizationConformancePackResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.string_with_char_limit256


class PutOrganizationConformancePackResponse(TypedDict, closed=True):
    organization_conformance_pack_arn: NotRequired[
        "capo_config_service.types.string_with_char_limit256.StringWithCharLimit256"
    ]
    """<p>ARN of the organization conformance pack.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutOrganizationConformancePackResponse:
    out: PutOrganizationConformancePackResponse = {}  # type: ignore[typeddict-item]
    if data.get("OrganizationConformancePackArn") is not None:
        out["organization_conformance_pack_arn"] = data[
            "OrganizationConformancePackArn"
        ]
    return out
