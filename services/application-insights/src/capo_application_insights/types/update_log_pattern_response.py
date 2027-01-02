"""Generated from Smithy shape ``com.amazonaws.applicationinsights#UpdateLogPatternResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_insights.types.log_pattern
    import capo_application_insights.types.resource_group_name


class UpdateLogPatternResponse(TypedDict, closed=True):
    resource_group_name: NotRequired[
        "capo_application_insights.types.resource_group_name.ResourceGroupName"
    ]
    """<p>The name of the resource group.</p>"""
    log_pattern: NotRequired["capo_application_insights.types.log_pattern.LogPattern"]
    """<p>The successfully created log pattern.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateLogPatternResponse:
    out: UpdateLogPatternResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceGroupName") is not None:
        out["resource_group_name"] = data["ResourceGroupName"]
    if data.get("LogPattern") is not None:
        import capo_application_insights.types.log_pattern

        out["log_pattern"] = (
            capo_application_insights.types.log_pattern._deserialize_aws_json_1_1(
                data["LogPattern"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateLogPatternResponse:
    out: UpdateLogPatternResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceGroupName") is not None:
        out["resource_group_name"] = data["ResourceGroupName"]
    if data.get("LogPattern") is not None:
        import capo_application_insights.types.log_pattern

        out["log_pattern"] = (
            capo_application_insights.types.log_pattern._deserialize_cbor(
                data["LogPattern"]
            )
        )
    return out
