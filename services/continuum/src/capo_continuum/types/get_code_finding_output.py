"""Generated from Smithy shape ``com.amazonaws.continuum#GetCodeFindingOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.affected_package_list
    import capo_continuum.types.code_source_repository
    import capo_continuum.types.cve_id
    import capo_continuum.types.cwe_id_list
    import capo_continuum.types.environment_id
    import capo_continuum.types.finding_arn
    import capo_continuum.types.finding_category
    import capo_continuum.types.finding_code_snippet
    import capo_continuum.types.finding_description
    import capo_continuum.types.finding_discard_reason
    import capo_continuum.types.finding_file_path
    import capo_continuum.types.finding_id
    import capo_continuum.types.finding_ocsf_class
    import capo_continuum.types.finding_posture
    import capo_continuum.types.finding_resource_list
    import capo_continuum.types.finding_severity_id
    import capo_continuum.types.finding_source
    import capo_continuum.types.finding_status
    import capo_continuum.types.finding_status_message
    import capo_continuum.types.finding_string_list
    import capo_continuum.types.finding_title
    import capo_continuum.types.finding_type
    import capo_continuum.types.finding_validation
    import capo_continuum.types.finding_vulnerability_list
    import capo_continuum.types.issue_id
    import capo_continuum.types.not_pursued_reason
    import capo_continuum.types.scan_run_id
    import capo_continuum.types.source_finding_id


class GetCodeFindingOutput(TypedDict, closed=True):
    type: "capo_continuum.types.finding_type.FindingType"
    """<p>What kind of finding this is, and who produced it.</p>"""
    title: "capo_continuum.types.finding_title.FindingTitle"
    """<p>The title.</p>"""
    severity: "capo_continuum.types.finding_severity_id.FindingSeverityId"
    """<p>The severity.</p>"""
    summary: NotRequired["capo_continuum.types.finding_description.FindingDescription"]
    """<p>The summary.</p>"""
    detailed_description: NotRequired[
        "capo_continuum.types.finding_description.FindingDescription"
    ]
    """<p>The detailed Description.</p>"""
    category: NotRequired["capo_continuum.types.finding_category.FindingCategory"]
    """<p>The category.</p>"""
    sub_category: NotRequired["capo_continuum.types.finding_category.FindingCategory"]
    """<p>The sub Category.</p>"""
    cwe_ids: NotRequired["capo_continuum.types.cwe_id_list.CweIdList"]
    """<p>The cwe Ids.</p>"""
    owasp_category: NotRequired["capo_continuum.types.finding_category.FindingCategory"]
    """<p>The owasp Category.</p>"""
    mitigation: NotRequired[
        "capo_continuum.types.finding_description.FindingDescription"
    ]
    """<p>The mitigation.</p>"""
    file_path: NotRequired["capo_continuum.types.finding_file_path.FindingFilePath"]
    """<p>The file Path.</p>"""
    line_number: NotRequired["int"]
    """<p>The line Number.</p>"""
    cve_id: NotRequired["capo_continuum.types.cve_id.CveId"]
    """<p>The identifier of the cve.</p>"""
    cvss_base_score: NotRequired["float"]
    """<p>The cvss Base Score.</p>"""
    affected_packages: NotRequired[
        "capo_continuum.types.affected_package_list.AffectedPackageList"
    ]
    """<p>The affected Packages.</p>"""
    vulnerable_code: NotRequired[
        "capo_continuum.types.finding_code_snippet.FindingCodeSnippet"
    ]
    """<p>The vulnerable Code.</p>"""
    relevant_inputs: NotRequired[
        "capo_continuum.types.finding_string_list.FindingStringList"
    ]
    """<p>The relevant Inputs.</p>"""
    steps_to_reproduce: NotRequired[
        "capo_continuum.types.finding_string_list.FindingStringList"
    ]
    """<p>The steps To Reproduce.</p>"""
    validation: NotRequired["capo_continuum.types.finding_validation.FindingValidation"]
    """The validator's assessment. Absent when no validation ran."""
    end_line: NotRequired["int"]
    """<p>The end Line.</p>"""
    mitre_techniques: NotRequired[
        "capo_continuum.types.finding_string_list.FindingStringList"
    ]
    """<p>The mitre Techniques.</p>"""
    remediation_references: NotRequired[
        "capo_continuum.types.finding_string_list.FindingStringList"
    ]
    """<p>The remediation References.</p>"""
    ocsf_class: NotRequired["capo_continuum.types.finding_ocsf_class.FindingOcsfClass"]
    """<p>The ocsf Class.</p>"""
    ocsf_schema_version: NotRequired[
        "capo_continuum.types.finding_category.FindingCategory"
    ]
    """<p>The ocsf Schema Version.</p>"""
    product_name: NotRequired["capo_continuum.types.finding_category.FindingCategory"]
    """<p>The product Name.</p>"""
    product_vendor_name: NotRequired[
        "capo_continuum.types.finding_category.FindingCategory"
    ]
    """<p>The product Vendor Name.</p>"""
    product_version: NotRequired[
        "capo_continuum.types.finding_category.FindingCategory"
    ]
    """<p>The product Version.</p>"""
    source_status: NotRequired["capo_continuum.types.finding_category.FindingCategory"]
    """<p>The source Status.</p>"""
    source_status_id: NotRequired["int"]
    """<p>The identifier of the source Status.</p>"""
    first_seen_at: NotRequired["datetime.datetime"]
    """<p>The first Seen At.</p>"""
    finding_types: NotRequired[
        "capo_continuum.types.finding_string_list.FindingStringList"
    ]
    """<p>The finding Types.</p>"""
    vulnerabilities: NotRequired[
        "capo_continuum.types.finding_vulnerability_list.FindingVulnerabilityList"
    ]
    """<p>The vulnerabilities.</p>"""
    resources: NotRequired[
        "capo_continuum.types.finding_resource_list.FindingResourceList"
    ]
    """<p>The resources.</p>"""
    posture: NotRequired["capo_continuum.types.finding_posture.FindingPosture"]
    """The compliance posture, for an Application Security Posture Finding. Absent for a vulnerability finding."""
    finding_id: "capo_continuum.types.finding_id.FindingId"
    """<p>The identifier of the finding.</p>"""
    finding_arn: "capo_continuum.types.finding_arn.FindingArn"
    """<p>The Amazon Resource Name (ARN) of the finding.</p>"""
    environment_id: "capo_continuum.types.environment_id.EnvironmentId"
    """<p>The identifier of the environment.</p>"""
    source: "capo_continuum.types.finding_source.FindingSource"
    """<p>The source.</p>"""
    source_finding_id: "capo_continuum.types.source_finding_id.SourceFindingId"
    """<p>The identifier of the source Finding.</p>"""
    reported_at: "datetime.datetime"
    """<p>The reported At.</p>"""
    status: "capo_continuum.types.finding_status.FindingStatus"
    """<p>The lifecycle status of a finding as it moves through Continuum's processing pipeline. CONFIRMED, DISCARDED, and NOT_PURSUED are terminal states. A CONFIRMED finding is associated with an issue, which owns the subsequent remediation lifecycle. The finding's own status doesn't change after that.</p>"""
    status_updated_at: "datetime.datetime"
    """<p>The status Updated At.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the resource was created.</p>"""
    scan_run_id: NotRequired["capo_continuum.types.scan_run_id.ScanRunId"]
    """<p>The identifier of the scan Run.</p>"""
    status_message: NotRequired[
        "capo_continuum.types.finding_status_message.FindingStatusMessage"
    ]
    """<p>The status Message.</p>"""
    discard_reason: NotRequired[
        "capo_continuum.types.finding_discard_reason.FindingDiscardReason"
    ]
    """<p>Why a finding was not escalated into an issue. Present only when status is DISCARDED.</p>"""
    discard_reasoning: NotRequired[
        "capo_continuum.types.finding_status_message.FindingStatusMessage"
    ]
    """<p>The discard Reasoning.</p>"""
    duplicate_of_issue_id: NotRequired["capo_continuum.types.issue_id.IssueId"]
    """<p>The identifier of the duplicate Of Issue.</p>"""
    created_issue_id: NotRequired["capo_continuum.types.issue_id.IssueId"]
    """<p>The identifier of the created Issue.</p>"""
    completed_at: NotRequired["datetime.datetime"]
    """<p>The completed At.</p>"""
    source_repository: NotRequired[
        "capo_continuum.types.code_source_repository.CodeSourceRepository"
    ]
    """The historical repository or archive this item came from. Absent when source lineage is not yet pinned, or when older records cannot be resolved. Absence means unknown, not the currently configured repository. An issue carries its primary finding's source; all sourced members must have compatible repository provenance."""
    not_pursued_reason: NotRequired[
        "capo_continuum.types.not_pursued_reason.NotPursuedReason"
    ]
    """<p>May be present when status is NOT_PURSUED: why Continuum did not pursue it. Only findings submitted with CreateCodeFinding are returned when not pursued, so in practice FOCUS_MODE.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetCodeFindingOutput) -> dict:
    out: dict = {}
    import capo_continuum.types.finding_type

    out["type"] = capo_continuum.types.finding_type.serialize_json(value["type"])
    out["title"] = value["title"]
    import capo_continuum.types.finding_severity_id

    out["severity"] = capo_continuum.types.finding_severity_id.serialize_json(
        value["severity"]
    )
    if "summary" in value:
        out["summary"] = value["summary"]
    if "detailed_description" in value:
        out["detailedDescription"] = value["detailed_description"]
    if "category" in value:
        out["category"] = value["category"]
    if "sub_category" in value:
        out["subCategory"] = value["sub_category"]
    if "cwe_ids" in value:
        import capo_continuum.types.cwe_id_list

        out["cweIds"] = capo_continuum.types.cwe_id_list.serialize_json(
            value["cwe_ids"]
        )
    if "owasp_category" in value:
        out["owaspCategory"] = value["owasp_category"]
    if "mitigation" in value:
        out["mitigation"] = value["mitigation"]
    if "file_path" in value:
        out["filePath"] = value["file_path"]
    if "line_number" in value:
        out["lineNumber"] = value["line_number"]
    if "cve_id" in value:
        out["cveId"] = value["cve_id"]
    if "cvss_base_score" in value:
        out["cvssBaseScore"] = (
            "NaN"
            if value["cvss_base_score"] != value["cvss_base_score"]
            else "Infinity"
            if value["cvss_base_score"] == float("inf")
            else "-Infinity"
            if value["cvss_base_score"] == float("-inf")
            else value["cvss_base_score"]
        )
    if "affected_packages" in value:
        import capo_continuum.types.affected_package_list

        out["affectedPackages"] = (
            capo_continuum.types.affected_package_list.serialize_json(
                value["affected_packages"]
            )
        )
    if "vulnerable_code" in value:
        out["vulnerableCode"] = value["vulnerable_code"]
    if "relevant_inputs" in value:
        import capo_continuum.types.finding_string_list

        out["relevantInputs"] = capo_continuum.types.finding_string_list.serialize_json(
            value["relevant_inputs"]
        )
    if "steps_to_reproduce" in value:
        import capo_continuum.types.finding_string_list

        out["stepsToReproduce"] = (
            capo_continuum.types.finding_string_list.serialize_json(
                value["steps_to_reproduce"]
            )
        )
    if "validation" in value:
        import capo_continuum.types.finding_validation

        out["validation"] = capo_continuum.types.finding_validation.serialize_json(
            value["validation"]
        )
    if "end_line" in value:
        out["endLine"] = value["end_line"]
    if "mitre_techniques" in value:
        import capo_continuum.types.finding_string_list

        out["mitreTechniques"] = (
            capo_continuum.types.finding_string_list.serialize_json(
                value["mitre_techniques"]
            )
        )
    if "remediation_references" in value:
        import capo_continuum.types.finding_string_list

        out["remediationReferences"] = (
            capo_continuum.types.finding_string_list.serialize_json(
                value["remediation_references"]
            )
        )
    if "ocsf_class" in value:
        import capo_continuum.types.finding_ocsf_class

        out["ocsfClass"] = capo_continuum.types.finding_ocsf_class.serialize_json(
            value["ocsf_class"]
        )
    if "ocsf_schema_version" in value:
        out["ocsfSchemaVersion"] = value["ocsf_schema_version"]
    if "product_name" in value:
        out["productName"] = value["product_name"]
    if "product_vendor_name" in value:
        out["productVendorName"] = value["product_vendor_name"]
    if "product_version" in value:
        out["productVersion"] = value["product_version"]
    if "source_status" in value:
        out["sourceStatus"] = value["source_status"]
    if "source_status_id" in value:
        out["sourceStatusId"] = value["source_status_id"]
    if "first_seen_at" in value:
        import capo_continuum._protocol.serialize

        out["firstSeenAt"] = capo_continuum._protocol.serialize.fmt_date_time(
            value["first_seen_at"]
        )
    if "finding_types" in value:
        import capo_continuum.types.finding_string_list

        out["findingTypes"] = capo_continuum.types.finding_string_list.serialize_json(
            value["finding_types"]
        )
    if "vulnerabilities" in value:
        import capo_continuum.types.finding_vulnerability_list

        out["vulnerabilities"] = (
            capo_continuum.types.finding_vulnerability_list.serialize_json(
                value["vulnerabilities"]
            )
        )
    if "resources" in value:
        import capo_continuum.types.finding_resource_list

        out["resources"] = capo_continuum.types.finding_resource_list.serialize_json(
            value["resources"]
        )
    if "posture" in value:
        import capo_continuum.types.finding_posture

        out["posture"] = capo_continuum.types.finding_posture.serialize_json(
            value["posture"]
        )
    out["findingId"] = value["finding_id"]
    out["findingArn"] = value["finding_arn"]
    out["environmentId"] = value["environment_id"]
    out["source"] = value["source"]
    out["sourceFindingId"] = value["source_finding_id"]
    import capo_continuum._protocol.serialize

    out["reportedAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["reported_at"]
    )
    import capo_continuum.types.finding_status

    out["status"] = capo_continuum.types.finding_status.serialize_json(value["status"])
    import capo_continuum._protocol.serialize

    out["statusUpdatedAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["status_updated_at"]
    )
    import capo_continuum._protocol.serialize

    out["createdAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["created_at"]
    )
    if "scan_run_id" in value:
        out["scanRunId"] = value["scan_run_id"]
    if "status_message" in value:
        out["statusMessage"] = value["status_message"]
    if "discard_reason" in value:
        import capo_continuum.types.finding_discard_reason

        out["discardReason"] = (
            capo_continuum.types.finding_discard_reason.serialize_json(
                value["discard_reason"]
            )
        )
    if "discard_reasoning" in value:
        out["discardReasoning"] = value["discard_reasoning"]
    if "duplicate_of_issue_id" in value:
        out["duplicateOfIssueId"] = value["duplicate_of_issue_id"]
    if "created_issue_id" in value:
        out["createdIssueId"] = value["created_issue_id"]
    if "completed_at" in value:
        import capo_continuum._protocol.serialize

        out["completedAt"] = capo_continuum._protocol.serialize.fmt_date_time(
            value["completed_at"]
        )
    if "source_repository" in value:
        import capo_continuum.types.code_source_repository

        out["sourceRepository"] = (
            capo_continuum.types.code_source_repository.serialize_json(
                value["source_repository"]
            )
        )
    if "not_pursued_reason" in value:
        import capo_continuum.types.not_pursued_reason

        out["notPursuedReason"] = (
            capo_continuum.types.not_pursued_reason.serialize_json(
                value["not_pursued_reason"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetCodeFindingOutput:
    out: GetCodeFindingOutput = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_continuum.types.finding_type

        out["type"] = capo_continuum.types.finding_type.deserialize_json(data["type"])
    else:
        import typing

        out["type"] = typing.cast("capo_continuum.types.finding_type.FindingType", "")
    if data.get("title") is not None:
        out["title"] = data["title"]
    else:
        out["title"] = ""
    if data.get("severity") is not None:
        import capo_continuum.types.finding_severity_id

        out["severity"] = capo_continuum.types.finding_severity_id.deserialize_json(
            data["severity"]
        )
    else:
        import typing

        out["severity"] = typing.cast(
            "capo_continuum.types.finding_severity_id.FindingSeverityId", ""
        )
    if data.get("summary") is not None:
        out["summary"] = data["summary"]
    if data.get("detailedDescription") is not None:
        out["detailed_description"] = data["detailedDescription"]
    if data.get("category") is not None:
        out["category"] = data["category"]
    if data.get("subCategory") is not None:
        out["sub_category"] = data["subCategory"]
    if data.get("cweIds") is not None:
        import capo_continuum.types.cwe_id_list

        out["cwe_ids"] = capo_continuum.types.cwe_id_list.deserialize_json(
            data["cweIds"]
        )
    if data.get("owaspCategory") is not None:
        out["owasp_category"] = data["owaspCategory"]
    if data.get("mitigation") is not None:
        out["mitigation"] = data["mitigation"]
    if data.get("filePath") is not None:
        out["file_path"] = data["filePath"]
    if data.get("lineNumber") is not None:
        out["line_number"] = data["lineNumber"]
    if data.get("cveId") is not None:
        out["cve_id"] = data["cveId"]
    if data.get("cvssBaseScore") is not None:
        out["cvss_base_score"] = float(data["cvssBaseScore"])
    if data.get("affectedPackages") is not None:
        import capo_continuum.types.affected_package_list

        out["affected_packages"] = (
            capo_continuum.types.affected_package_list.deserialize_json(
                data["affectedPackages"]
            )
        )
    if data.get("vulnerableCode") is not None:
        out["vulnerable_code"] = data["vulnerableCode"]
    if data.get("relevantInputs") is not None:
        import capo_continuum.types.finding_string_list

        out["relevant_inputs"] = (
            capo_continuum.types.finding_string_list.deserialize_json(
                data["relevantInputs"]
            )
        )
    if data.get("stepsToReproduce") is not None:
        import capo_continuum.types.finding_string_list

        out["steps_to_reproduce"] = (
            capo_continuum.types.finding_string_list.deserialize_json(
                data["stepsToReproduce"]
            )
        )
    if data.get("validation") is not None:
        import capo_continuum.types.finding_validation

        out["validation"] = capo_continuum.types.finding_validation.deserialize_json(
            data["validation"]
        )
    if data.get("endLine") is not None:
        out["end_line"] = data["endLine"]
    if data.get("mitreTechniques") is not None:
        import capo_continuum.types.finding_string_list

        out["mitre_techniques"] = (
            capo_continuum.types.finding_string_list.deserialize_json(
                data["mitreTechniques"]
            )
        )
    if data.get("remediationReferences") is not None:
        import capo_continuum.types.finding_string_list

        out["remediation_references"] = (
            capo_continuum.types.finding_string_list.deserialize_json(
                data["remediationReferences"]
            )
        )
    if data.get("ocsfClass") is not None:
        import capo_continuum.types.finding_ocsf_class

        out["ocsf_class"] = capo_continuum.types.finding_ocsf_class.deserialize_json(
            data["ocsfClass"]
        )
    if data.get("ocsfSchemaVersion") is not None:
        out["ocsf_schema_version"] = data["ocsfSchemaVersion"]
    if data.get("productName") is not None:
        out["product_name"] = data["productName"]
    if data.get("productVendorName") is not None:
        out["product_vendor_name"] = data["productVendorName"]
    if data.get("productVersion") is not None:
        out["product_version"] = data["productVersion"]
    if data.get("sourceStatus") is not None:
        out["source_status"] = data["sourceStatus"]
    if data.get("sourceStatusId") is not None:
        out["source_status_id"] = data["sourceStatusId"]
    if data.get("firstSeenAt") is not None:
        import datetime

        out["first_seen_at"] = datetime.datetime.fromisoformat(
            data["firstSeenAt"].replace("Z", "+00:00")
        )
    if data.get("findingTypes") is not None:
        import capo_continuum.types.finding_string_list

        out["finding_types"] = (
            capo_continuum.types.finding_string_list.deserialize_json(
                data["findingTypes"]
            )
        )
    if data.get("vulnerabilities") is not None:
        import capo_continuum.types.finding_vulnerability_list

        out["vulnerabilities"] = (
            capo_continuum.types.finding_vulnerability_list.deserialize_json(
                data["vulnerabilities"]
            )
        )
    if data.get("resources") is not None:
        import capo_continuum.types.finding_resource_list

        out["resources"] = capo_continuum.types.finding_resource_list.deserialize_json(
            data["resources"]
        )
    if data.get("posture") is not None:
        import capo_continuum.types.finding_posture

        out["posture"] = capo_continuum.types.finding_posture.deserialize_json(
            data["posture"]
        )
    if data.get("findingId") is not None:
        out["finding_id"] = data["findingId"]
    else:
        out["finding_id"] = ""
    if data.get("findingArn") is not None:
        out["finding_arn"] = data["findingArn"]
    else:
        out["finding_arn"] = ""
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    else:
        out["environment_id"] = ""
    if data.get("source") is not None:
        out["source"] = data["source"]
    else:
        out["source"] = ""
    if data.get("sourceFindingId") is not None:
        out["source_finding_id"] = data["sourceFindingId"]
    else:
        out["source_finding_id"] = ""
    if data.get("reportedAt") is not None:
        import datetime

        out["reported_at"] = datetime.datetime.fromisoformat(
            data["reportedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["reported_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("status") is not None:
        import capo_continuum.types.finding_status

        out["status"] = capo_continuum.types.finding_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_continuum.types.finding_status.FindingStatus", ""
        )
    if data.get("statusUpdatedAt") is not None:
        import datetime

        out["status_updated_at"] = datetime.datetime.fromisoformat(
            data["statusUpdatedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["status_updated_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("scanRunId") is not None:
        out["scan_run_id"] = data["scanRunId"]
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("discardReason") is not None:
        import capo_continuum.types.finding_discard_reason

        out["discard_reason"] = (
            capo_continuum.types.finding_discard_reason.deserialize_json(
                data["discardReason"]
            )
        )
    if data.get("discardReasoning") is not None:
        out["discard_reasoning"] = data["discardReasoning"]
    if data.get("duplicateOfIssueId") is not None:
        out["duplicate_of_issue_id"] = data["duplicateOfIssueId"]
    if data.get("createdIssueId") is not None:
        out["created_issue_id"] = data["createdIssueId"]
    if data.get("completedAt") is not None:
        import datetime

        out["completed_at"] = datetime.datetime.fromisoformat(
            data["completedAt"].replace("Z", "+00:00")
        )
    if data.get("sourceRepository") is not None:
        import capo_continuum.types.code_source_repository

        out["source_repository"] = (
            capo_continuum.types.code_source_repository.deserialize_json(
                data["sourceRepository"]
            )
        )
    if data.get("notPursuedReason") is not None:
        import capo_continuum.types.not_pursued_reason

        out["not_pursued_reason"] = (
            capo_continuum.types.not_pursued_reason.deserialize_json(
                data["notPursuedReason"]
            )
        )
    return out
