"""Generated from Smithy shape ``com.amazonaws.assurance#Framework``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.environment_id
    import capo_assurance.types.framework_description
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_title
    import capo_assurance.types.framework_type
    import capo_assurance.types.framework_version
    import capo_assurance.types.release_status


class Framework(TypedDict, closed=True):
    type: "capo_assurance.types.framework_type.FrameworkType"
    """<p>The type of the compliance framework.</p>"""
    framework_name: NotRequired["capo_assurance.types.framework_name.FrameworkName"]
    """<p>The name of the framework. Names that begin with <code>AWS:</code> are reserved for AWS managed frameworks.</p>"""
    environment: NotRequired["capo_assurance.types.environment_id.EnvironmentId"]
    """<p>The governance environment the framework belongs to. Present for CUSTOM frameworks.</p>"""
    framework_version: NotRequired[
        "capo_assurance.types.framework_version.FrameworkVersion"
    ]
    """<p>The version that you assigned to the framework.</p>"""
    title: NotRequired["capo_assurance.types.framework_title.FrameworkTitle"]
    """<p>The human-readable title of the framework.</p>"""
    description: NotRequired[
        "capo_assurance.types.framework_description.FrameworkDescription"
    ]
    """<p>The optional description of the framework.</p>"""
    status: NotRequired["capo_assurance.types.release_status.ReleaseStatus"]
    """<p>The lifecycle status of the framework.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the framework was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the framework was last updated.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: Framework) -> dict:
    out: dict = {}
    import capo_assurance.types.framework_type

    out["type"] = capo_assurance.types.framework_type.serialize_cbor(value["type"])
    if "framework_name" in value:
        out["frameworkName"] = value["framework_name"]
    if "environment" in value:
        out["environment"] = value["environment"]
    if "framework_version" in value:
        out["frameworkVersion"] = value["framework_version"]
    if "title" in value:
        out["title"] = value["title"]
    if "description" in value:
        out["description"] = value["description"]
    if "status" in value:
        import capo_assurance.types.release_status

        out["status"] = capo_assurance.types.release_status.serialize_cbor(
            value["status"]
        )
    if "created_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["createdAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["updatedAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["updated_at"]
        )
    return out


def deserialize_cbor(data: dict) -> Framework:
    out: Framework = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_assurance.types.framework_type

        out["type"] = capo_assurance.types.framework_type.deserialize_cbor(data["type"])
    else:
        import typing

        out["type"] = typing.cast(
            "capo_assurance.types.framework_type.FrameworkType", ""
        )
    if data.get("frameworkName") is not None:
        out["framework_name"] = data["frameworkName"]
    if data.get("environment") is not None:
        out["environment"] = data["environment"]
    if data.get("frameworkVersion") is not None:
        out["framework_version"] = data["frameworkVersion"]
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("status") is not None:
        import capo_assurance.types.release_status

        out["status"] = capo_assurance.types.release_status.deserialize_cbor(
            data["status"]
        )
    if data.get("createdAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["created_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["updated_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    return out
