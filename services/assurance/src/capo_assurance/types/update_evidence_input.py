"""Generated from Smithy shape ``com.amazonaws.assurance#UpdateEvidenceInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.control_reference_list
    import capo_assurance.types.environment_arn
    import capo_assurance.types.evidence_description
    import capo_assurance.types.evidence_title
    import capo_assurance.types.link_mode
    import capo_assurance.types.project_name


class UpdateEvidenceInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    evidence_id: "str"
    """<p>The unique identifier of the evidence item.</p>"""
    title: NotRequired["capo_assurance.types.evidence_title.EvidenceTitle"]
    """<p>The optional new title.</p>"""
    description: NotRequired[
        "capo_assurance.types.evidence_description.EvidenceDescription"
    ]
    """<p>The optional new description.</p>"""
    add_control_reference_links: NotRequired[
        "capo_assurance.types.control_reference_list.ControlReferenceList"
    ]
    """<p>The control links to add.</p>"""
    remove_control_reference_links: NotRequired[
        "capo_assurance.types.control_reference_list.ControlReferenceList"
    ]
    """<p>The control links to remove. AWS Assurance doesn't suggest removed links again.</p>"""
    link_mode: NotRequired["capo_assurance.types.link_mode.LinkMode"]
    """<p>Controls whether AWS Assurance analyzes the latest version of the evidence again and suggests new control links. Specify one of the following values:</p> <ul> <li> <p> <code>AUTO</code> – Starts an analysis. The analysis only adds links. It keeps existing links, and it doesn't suggest links that you removed.</p> </li> <li> <p> <code>MANUAL</code> – Doesn't run an analysis. This is the default if you omit this parameter.</p> </li> </ul> <p>You can't specify <code>DISABLED</code>. If an analysis that started less than 10 minutes ago is still running, AWS Assurance returns a <code>ConflictException</code>. Other changes in the same request might already be applied, so it's safe to retry.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateEvidenceInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["project"] = value["project"]
    out["evidenceId"] = value["evidence_id"]
    if "title" in value:
        out["title"] = value["title"]
    if "description" in value:
        out["description"] = value["description"]
    if "add_control_reference_links" in value:
        import capo_assurance.types.control_reference_list

        out["addControlReferenceLinks"] = (
            capo_assurance.types.control_reference_list.serialize_cbor(
                value["add_control_reference_links"]
            )
        )
    if "remove_control_reference_links" in value:
        import capo_assurance.types.control_reference_list

        out["removeControlReferenceLinks"] = (
            capo_assurance.types.control_reference_list.serialize_cbor(
                value["remove_control_reference_links"]
            )
        )
    if "link_mode" in value:
        import capo_assurance.types.link_mode

        out["linkMode"] = capo_assurance.types.link_mode.serialize_cbor(
            value["link_mode"]
        )
    return out


def deserialize_cbor(data: dict) -> UpdateEvidenceInput:
    out: UpdateEvidenceInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    if data.get("evidenceId") is not None:
        out["evidence_id"] = data["evidenceId"]
    else:
        out["evidence_id"] = ""
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("addControlReferenceLinks") is not None:
        import capo_assurance.types.control_reference_list

        out["add_control_reference_links"] = (
            capo_assurance.types.control_reference_list.deserialize_cbor(
                data["addControlReferenceLinks"]
            )
        )
    if data.get("removeControlReferenceLinks") is not None:
        import capo_assurance.types.control_reference_list

        out["remove_control_reference_links"] = (
            capo_assurance.types.control_reference_list.deserialize_cbor(
                data["removeControlReferenceLinks"]
            )
        )
    if data.get("linkMode") is not None:
        import capo_assurance.types.link_mode

        out["link_mode"] = capo_assurance.types.link_mode.deserialize_cbor(
            data["linkMode"]
        )
    return out


def redact_sensitive(value: UpdateEvidenceInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "title" in value:
        out["title"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
