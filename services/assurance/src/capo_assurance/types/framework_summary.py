"""Generated from Smithy shape ``com.amazonaws.assurance#FrameworkSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_id
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_title
    import capo_assurance.types.framework_type
    import capo_assurance.types.framework_version
    import capo_assurance.types.release_status


class FrameworkSummary(TypedDict, closed=True):
    type: "capo_assurance.types.framework_type.FrameworkType"
    """<p>The type of the compliance framework.</p>"""
    framework: NotRequired["capo_assurance.types.framework_name.FrameworkName"]
    """<p>The name of the compliance framework.</p>"""
    environment: NotRequired["capo_assurance.types.environment_id.EnvironmentId"]
    """<p>The name of the governance environment the framework belongs to.</p>"""
    framework_version: NotRequired[
        "capo_assurance.types.framework_version.FrameworkVersion"
    ]
    """<p>The framework version.</p>"""
    title: NotRequired["capo_assurance.types.framework_title.FrameworkTitle"]
    """<p>The human-readable title of the framework.</p>"""
    status: NotRequired["capo_assurance.types.release_status.ReleaseStatus"]
    """<p>The lifecycle status of the framework.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: FrameworkSummary) -> dict:
    out: dict = {}
    import capo_assurance.types.framework_type

    out["type"] = capo_assurance.types.framework_type.serialize_cbor(value["type"])
    if "framework" in value:
        out["framework"] = value["framework"]
    if "environment" in value:
        out["environment"] = value["environment"]
    if "framework_version" in value:
        out["frameworkVersion"] = value["framework_version"]
    if "title" in value:
        out["title"] = value["title"]
    if "status" in value:
        import capo_assurance.types.release_status

        out["status"] = capo_assurance.types.release_status.serialize_cbor(
            value["status"]
        )
    return out


def deserialize_cbor(data: dict) -> FrameworkSummary:
    out: FrameworkSummary = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_assurance.types.framework_type

        out["type"] = capo_assurance.types.framework_type.deserialize_cbor(data["type"])
    else:
        import typing

        out["type"] = typing.cast(
            "capo_assurance.types.framework_type.FrameworkType", ""
        )
    if data.get("framework") is not None:
        out["framework"] = data["framework"]
    if data.get("environment") is not None:
        out["environment"] = data["environment"]
    if data.get("frameworkVersion") is not None:
        out["framework_version"] = data["frameworkVersion"]
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("status") is not None:
        import capo_assurance.types.release_status

        out["status"] = capo_assurance.types.release_status.deserialize_cbor(
            data["status"]
        )
    return out
