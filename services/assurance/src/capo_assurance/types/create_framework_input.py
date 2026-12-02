"""Generated from Smithy shape ``com.amazonaws.assurance#CreateFrameworkInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn
    import capo_assurance.types.framework_description
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_title
    import capo_assurance.types.framework_version


class CreateFrameworkInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the framework. The name must not start with <code>AWS:</code>.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The version that you assign to the framework.</p>"""
    title: NotRequired["capo_assurance.types.framework_title.FrameworkTitle"]
    """<p>The human-readable title of the framework.</p>"""
    description: NotRequired[
        "capo_assurance.types.framework_description.FrameworkDescription"
    ]
    """<p>A description of the framework.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateFrameworkInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    if "title" in value:
        out["title"] = value["title"]
    if "description" in value:
        out["description"] = value["description"]
    return out


def deserialize_cbor(data: dict) -> CreateFrameworkInput:
    out: CreateFrameworkInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("framework") is not None:
        out["framework"] = data["framework"]
    else:
        out["framework"] = ""
    if data.get("frameworkVersion") is not None:
        out["framework_version"] = data["frameworkVersion"]
    else:
        out["framework_version"] = ""
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    return out
