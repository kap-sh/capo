"""Generated from Smithy shape ``com.amazonaws.synthetics#EngineConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.browser_type
    import capo_synthetics.types.function_arn


class EngineConfig(TypedDict, closed=True):
    engine_arn: NotRequired["capo_synthetics.types.function_arn.FunctionArn"]
    """<p>Each engine configuration contains the ARN of the Lambda function that is used as the canary's engine for a specific browser type. </p>"""
    browser_type: NotRequired["capo_synthetics.types.browser_type.BrowserType"]
    """<p>The browser type associated with this engine configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EngineConfig:
    out: EngineConfig = {}  # type: ignore[typeddict-item]
    if data.get("EngineArn") is not None:
        out["engine_arn"] = data["EngineArn"]
    if data.get("BrowserType") is not None:
        import capo_synthetics.types.browser_type

        out["browser_type"] = capo_synthetics.types.browser_type._deserialize_json(
            data["BrowserType"]
        )
    return out
