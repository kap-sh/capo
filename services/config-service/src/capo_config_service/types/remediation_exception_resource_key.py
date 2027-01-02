"""Generated from Smithy shape ``com.amazonaws.configservice#RemediationExceptionResourceKey``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.string_with_char_limit256
    import capo_config_service.types.string_with_char_limit1024


class RemediationExceptionResourceKey(TypedDict, closed=True):
    resource_type: NotRequired[
        "capo_config_service.types.string_with_char_limit256.StringWithCharLimit256"
    ]
    """<p>The type of a resource.</p>"""
    resource_id: NotRequired[
        "capo_config_service.types.string_with_char_limit1024.StringWithCharLimit1024"
    ]
    """<p>The ID of the resource (for example., sg-xxxxxx).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RemediationExceptionResourceKey) -> dict:
    out: dict = {}
    if "resource_type" in value:
        out["ResourceType"] = value["resource_type"]
    if "resource_id" in value:
        out["ResourceId"] = value["resource_id"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> RemediationExceptionResourceKey:
    out: RemediationExceptionResourceKey = {}  # type: ignore[typeddict-item]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    return out
