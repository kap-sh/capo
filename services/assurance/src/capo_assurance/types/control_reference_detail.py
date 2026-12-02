"""Generated from Smithy shape ``com.amazonaws.assurance#ControlReferenceDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.link_source


class ControlReferenceDetail(TypedDict, closed=True):
    framework: "str"
    """<p>The framework identifier.</p>"""
    framework_version: "str"
    """<p>The framework version.</p>"""
    control_id: "str"
    """<p>The control identifier within the framework.</p>"""
    link_source: NotRequired["capo_assurance.types.link_source.LinkSource"]
    """<p>The source of the link. The value is one of the following:</p> <ul> <li> <p> <code>AUTO</code> – AWS Assurance added the link based on the evidence content.</p> </li> <li> <p> <code>MANUAL</code> – You added the link.</p> </li> </ul>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ControlReferenceDetail) -> dict:
    out: dict = {}
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    out["controlId"] = value["control_id"]
    if "link_source" in value:
        import capo_assurance.types.link_source

        out["linkSource"] = capo_assurance.types.link_source.serialize_cbor(
            value["link_source"]
        )
    return out


def deserialize_cbor(data: dict) -> ControlReferenceDetail:
    out: ControlReferenceDetail = {}  # type: ignore[typeddict-item]
    if data.get("framework") is not None:
        out["framework"] = data["framework"]
    else:
        out["framework"] = ""
    if data.get("frameworkVersion") is not None:
        out["framework_version"] = data["frameworkVersion"]
    else:
        out["framework_version"] = ""
    if data.get("controlId") is not None:
        out["control_id"] = data["controlId"]
    else:
        out["control_id"] = ""
    if data.get("linkSource") is not None:
        import capo_assurance.types.link_source

        out["link_source"] = capo_assurance.types.link_source.deserialize_cbor(
            data["linkSource"]
        )
    return out
