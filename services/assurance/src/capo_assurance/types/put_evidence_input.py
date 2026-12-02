"""Generated from Smithy shape ``com.amazonaws.assurance#PutEvidenceInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.connection_id
    import capo_assurance.types.control_reference_list
    import capo_assurance.types.environment_arn
    import capo_assurance.types.evidence_content
    import capo_assurance.types.evidence_description
    import capo_assurance.types.evidence_purpose
    import capo_assurance.types.evidence_reference
    import capo_assurance.types.evidence_title
    import capo_assurance.types.link_mode
    import capo_assurance.types.project_name


class PutEvidenceInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The Amazon Resource Name (ARN) of this governance environment.</p>"""
    content: NotRequired["capo_assurance.types.evidence_content.EvidenceContent"]
    """<p>The file content. Required for a direct upload. You can't specify both <code>content</code> and <code>reference</code>.</p>"""
    title: NotRequired["capo_assurance.types.evidence_title.EvidenceTitle"]
    """<p>The title of the evidence. When you create new evidence, AWS Assurance derives the evidence ID from the title, in the form <code>assurance://{sanitized-title}</code>.</p> <p>Required when you specify <code>content</code>. Optional when you specify <code>reference</code>. If you omit it, AWS Assurance uses the name of the referenced document.</p>"""
    description: NotRequired[
        "capo_assurance.types.evidence_description.EvidenceDescription"
    ]
    """<p>The optional description of the evidence.</p>"""
    evidence_id: NotRequired["str"]
    """<p>The ID of existing evidence. Specify it to add a new version of that evidence. Omit it to create new evidence.</p>"""
    content_mime_type: NotRequired["str"]
    """<p>The declared Multipurpose Internet Mail Extensions (MIME) type of the file, for example <code>application/pdf</code>. AWS Assurance checks the declared type against the actual file content. For the list of registered types, see <a href="https://www.iana.org/assignments/media-types/media-types.xhtml">Media Types</a> on the IANA website.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>Project scope for the evidence.</p>"""
    reference: NotRequired["capo_assurance.types.evidence_reference.EvidenceReference"]
    """<p>A link to the document. You can't specify both <code>reference</code> and <code>content</code>. Supported formats:</p> <ul> <li> <p>For a file in GitHub, a link in the form https://github.com/{owner}/{repo}/blob/{ref}/{path}.</p> </li> <li> <p>For a document in SharePoint, any link to the document in the form https://{tenant}.sharepoint.com/{path}, including a sharing link.</p> </li> <li> <p>For an object in Amazon S3, a URI in the form s3://{bucket}/{key}. The bucket must be the evidence bucket configured for the environment.</p> </li> </ul>"""
    connection_id: NotRequired["capo_assurance.types.connection_id.ConnectionId"]
    """<p>The ID of the connection to read <code>reference</code> through, as returned by <code>ListEnvironmentConnections</code>. Each new version of the document uses this connection too.</p> <p>Use this parameter only with <code>reference</code>.</p> <p>If you omit this parameter, the operation uses the single connection that can read the document. If the environment has more than one connection to the same provider, specify this parameter.</p>"""
    control_references: NotRequired[
        "capo_assurance.types.control_reference_list.ControlReferenceList"
    ]
    """<p>The controls to link the evidence to when you add it. You can specify control links only when <code>purpose</code> is <code>CONTROL_EVIDENCE</code>.</p>"""
    link_mode: NotRequired["capo_assurance.types.link_mode.LinkMode"]
    """<p>Specifies whether AWS Assurance analyzes the evidence and links it to relevant controls. A link shows that the evidence is relevant to a control, not that you meet the control. An assessment determines whether you meet the control. Specify one of the following values:</p> <ul> <li> <p> <code>AUTO</code> – AWS Assurance analyzes the evidence and adds control links.</p> </li> <li> <p> <code>MANUAL</code> – AWS Assurance doesn't analyze the evidence. You add control links yourself.</p> </li> </ul> <p>Automatic linking is available only to some accounts during the preview. If you omit this parameter, the default is <code>AUTO</code> for those accounts and <code>MANUAL</code> for all other accounts. Evidence whose <code>purpose</code> isn't <code>CONTROL_EVIDENCE</code> always has the mode <code>DISABLED</code>, which means that it can't be linked to controls. You can't specify <code>AUTO</code> for that evidence.</p>"""
    purpose: NotRequired["capo_assurance.types.evidence_purpose.EvidencePurpose"]
    """<p>What the evidence is for. Specify one of the following values:</p> <ul> <li> <p> <code>CONTROL_EVIDENCE</code> – Evidence that supports controls.</p> </li> <li> <p> <code>FRAMEWORK_SOURCE</code> – The document that you create a custom framework from. AWS Assurance never links this evidence to controls.</p> </li> </ul> <p>You can't specify <code>SCAN_EVIDENCE</code>. If you omit this parameter, a new version keeps the purpose of the existing evidence, and new evidence uses <code>CONTROL_EVIDENCE</code>. You can't change the purpose in a new version.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PutEvidenceInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    if "content" in value:
        import capo_assurance.types.evidence_content

        out["content"] = capo_assurance.types.evidence_content.serialize_cbor(
            value["content"]
        )
    if "title" in value:
        out["title"] = value["title"]
    if "description" in value:
        out["description"] = value["description"]
    if "evidence_id" in value:
        out["evidenceId"] = value["evidence_id"]
    if "content_mime_type" in value:
        out["contentMIMEType"] = value["content_mime_type"]
    out["project"] = value["project"]
    if "reference" in value:
        out["reference"] = value["reference"]
    if "connection_id" in value:
        out["connectionId"] = value["connection_id"]
    if "control_references" in value:
        import capo_assurance.types.control_reference_list

        out["controlReferences"] = (
            capo_assurance.types.control_reference_list.serialize_cbor(
                value["control_references"]
            )
        )
    if "link_mode" in value:
        import capo_assurance.types.link_mode

        out["linkMode"] = capo_assurance.types.link_mode.serialize_cbor(
            value["link_mode"]
        )
    if "purpose" in value:
        import capo_assurance.types.evidence_purpose

        out["purpose"] = capo_assurance.types.evidence_purpose.serialize_cbor(
            value["purpose"]
        )
    return out


def deserialize_cbor(data: dict) -> PutEvidenceInput:
    out: PutEvidenceInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("content") is not None:
        import capo_assurance.types.evidence_content

        out["content"] = capo_assurance.types.evidence_content.deserialize_cbor(
            data["content"]
        )
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("evidenceId") is not None:
        out["evidence_id"] = data["evidenceId"]
    if data.get("contentMIMEType") is not None:
        out["content_mime_type"] = data["contentMIMEType"]
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    if data.get("reference") is not None:
        out["reference"] = data["reference"]
    if data.get("connectionId") is not None:
        out["connection_id"] = data["connectionId"]
    if data.get("controlReferences") is not None:
        import capo_assurance.types.control_reference_list

        out["control_references"] = (
            capo_assurance.types.control_reference_list.deserialize_cbor(
                data["controlReferences"]
            )
        )
    if data.get("linkMode") is not None:
        import capo_assurance.types.link_mode

        out["link_mode"] = capo_assurance.types.link_mode.deserialize_cbor(
            data["linkMode"]
        )
    if data.get("purpose") is not None:
        import capo_assurance.types.evidence_purpose

        out["purpose"] = capo_assurance.types.evidence_purpose.deserialize_cbor(
            data["purpose"]
        )
    return out


def redact_sensitive(value: PutEvidenceInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "content" in value:
        out["content"] = "*** Sensitive Data Redacted ***"
    if "title" in value:
        out["title"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "reference" in value:
        out["reference"] = "*** Sensitive Data Redacted ***"
    return out
