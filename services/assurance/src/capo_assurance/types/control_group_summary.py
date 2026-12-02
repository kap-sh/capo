"""Generated from Smithy shape ``com.amazonaws.assurance#ControlGroupSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.control_description
    import capo_assurance.types.control_id
    import capo_assurance.types.control_title
    import capo_assurance.types.control_type
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version
    import capo_assurance.types.release_status


class ControlGroupSummary(TypedDict, closed=True):
    type: "capo_assurance.types.control_type.ControlType"
    """<p>The type of the control group.</p>"""
    control_id: "capo_assurance.types.control_id.ControlID"
    """<p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>"""
    framework: NotRequired["capo_assurance.types.framework_name.FrameworkName"]
    """<p>The name of the compliance framework.</p>"""
    framework_version: NotRequired[
        "capo_assurance.types.framework_version.FrameworkVersion"
    ]
    """<p>The version of the compliance framework.</p>"""
    title: "capo_assurance.types.control_title.ControlTitle"
    """<p>The human-readable title of the control group.</p>"""
    description: NotRequired[
        "capo_assurance.types.control_description.ControlDescription"
    ]
    """<p>A description of the control group.</p>"""
    status: NotRequired["capo_assurance.types.release_status.ReleaseStatus"]
    """<p>The lifecycle status of the control group.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ControlGroupSummary) -> dict:
    out: dict = {}
    import capo_assurance.types.control_type

    out["type"] = capo_assurance.types.control_type.serialize_cbor(value["type"])
    out["controlId"] = value["control_id"]
    if "framework" in value:
        out["framework"] = value["framework"]
    if "framework_version" in value:
        out["frameworkVersion"] = value["framework_version"]
    out["title"] = value["title"]
    if "description" in value:
        out["description"] = value["description"]
    if "status" in value:
        import capo_assurance.types.release_status

        out["status"] = capo_assurance.types.release_status.serialize_cbor(
            value["status"]
        )
    return out


def deserialize_cbor(data: dict) -> ControlGroupSummary:
    out: ControlGroupSummary = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_assurance.types.control_type

        out["type"] = capo_assurance.types.control_type.deserialize_cbor(data["type"])
    else:
        import typing

        out["type"] = typing.cast("capo_assurance.types.control_type.ControlType", "")
    if data.get("controlId") is not None:
        out["control_id"] = data["controlId"]
    else:
        out["control_id"] = ""
    if data.get("framework") is not None:
        out["framework"] = data["framework"]
    if data.get("frameworkVersion") is not None:
        out["framework_version"] = data["frameworkVersion"]
    if data.get("title") is not None:
        out["title"] = data["title"]
    else:
        out["title"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("status") is not None:
        import capo_assurance.types.release_status

        out["status"] = capo_assurance.types.release_status.deserialize_cbor(
            data["status"]
        )
    return out
