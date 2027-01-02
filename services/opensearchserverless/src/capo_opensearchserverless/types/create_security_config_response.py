"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#CreateSecurityConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.security_config_detail


class CreateSecurityConfigResponse(TypedDict, closed=True):
    security_config_detail: NotRequired[
        "capo_opensearchserverless.types.security_config_detail.SecurityConfigDetail"
    ]
    """<p>Details about the created security configuration.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateSecurityConfigResponse:
    out: CreateSecurityConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("securityConfigDetail") is not None:
        import capo_opensearchserverless.types.security_config_detail

        out["security_config_detail"] = (
            capo_opensearchserverless.types.security_config_detail._deserialize_aws_json_1_0(
                data["securityConfigDetail"]
            )
        )
    return out
