"""Generated from Smithy shape ``com.amazonaws.assurance#GetFrameworkInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version


class GetFrameworkInput(TypedDict, closed=True):
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The framework name.</p>"""
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The framework version.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetFrameworkInput) -> dict:
    out: dict = {}
    out["framework"] = value["framework"]
    out["environmentArn"] = value["environment_arn"]
    out["frameworkVersion"] = value["framework_version"]
    return out
