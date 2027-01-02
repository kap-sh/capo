"""Generated from Smithy shape ``com.amazonaws.ecrpublic#ImageScanFinding``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.date
    import capo_ecr_public.types.exploit_available
    import capo_ecr_public.types.finding_description
    import capo_ecr_public.types.finding_id
    import capo_ecr_public.types.fix_available
    import capo_ecr_public.types.package_vulnerability_details
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.remediation
    import capo_ecr_public.types.resource_list
    import capo_ecr_public.types.score
    import capo_ecr_public.types.score_details
    import capo_ecr_public.types.severity
    import capo_ecr_public.types.status
    import capo_ecr_public.types.title
    import capo_ecr_public.types.type


class ImageScanFinding(TypedDict, closed=True):
    aws_account_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID that's associated with the image.</p>"""
    finding_id: NotRequired["capo_ecr_public.types.finding_id.FindingId"]
    """<p>The ID of the finding.</p>"""
    description: NotRequired[
        "capo_ecr_public.types.finding_description.FindingDescription"
    ]
    """<p>The description of the finding.</p>"""
    first_observed_at: NotRequired["capo_ecr_public.types.date.Date"]
    """<p>The date and time that the finding was first observed.</p>"""
    last_observed_at: NotRequired["capo_ecr_public.types.date.Date"]
    """<p>The date and time that the finding was last observed.</p>"""
    package_vulnerability_details: NotRequired[
        "capo_ecr_public.types.package_vulnerability_details.PackageVulnerabilityDetails"
    ]
    """<p>An object that contains the details of a package vulnerability finding.</p>"""
    remediation: NotRequired["capo_ecr_public.types.remediation.Remediation"]
    """<p>An object that contains the details about how to remediate a finding.</p>"""
    resources: NotRequired["capo_ecr_public.types.resource_list.ResourceList"]
    """<p>Contains information about the resources involved in a finding.</p>"""
    score: "capo_ecr_public.types.score.Score"
    """<p>The Amazon Inspector score that's assigned to the finding.</p>"""
    score_details: NotRequired["capo_ecr_public.types.score_details.ScoreDetails"]
    """<p>An object that contains the details of the Amazon Inspector score.</p>"""
    severity: NotRequired["capo_ecr_public.types.severity.Severity"]
    """<p>The severity of the finding.</p>"""
    status: NotRequired["capo_ecr_public.types.status.Status"]
    """<p>The status of the finding.</p>"""
    title: NotRequired["capo_ecr_public.types.title.Title"]
    """<p>The title of the finding.</p>"""
    type: NotRequired["capo_ecr_public.types.type.Type"]
    """<p>The type of the finding.</p>"""
    updated_at: NotRequired["capo_ecr_public.types.date.Date"]
    """<p>The date and time the finding was last updated.</p>"""
    fix_available: NotRequired["capo_ecr_public.types.fix_available.FixAvailable"]
    """<p>Details on whether a fix is available through a version update. This value can be <code>YES</code>, <code>NO</code>, or <code>PARTIAL</code>. A <code>PARTIAL</code> fix means that some, but not all, of the packages identified in the finding have fixes available through updated versions.</p>"""
    exploit_available: NotRequired[
        "capo_ecr_public.types.exploit_available.ExploitAvailable"
    ]
    """<p>If a finding discovered in your environment has an exploit available. This value can be <code>YES</code> or <code>NO</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImageScanFinding:
    out: ImageScanFinding = {}  # type: ignore[typeddict-item]
    if data.get("awsAccountId") is not None:
        out["aws_account_id"] = data["awsAccountId"]
    if data.get("findingId") is not None:
        out["finding_id"] = data["findingId"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("firstObservedAt") is not None:
        import capo_ecr_public.types.date

        out["first_observed_at"] = capo_ecr_public.types.date._deserialize_aws_json_1_1(
            data["firstObservedAt"]
        )
    if data.get("lastObservedAt") is not None:
        import capo_ecr_public.types.date

        out["last_observed_at"] = capo_ecr_public.types.date._deserialize_aws_json_1_1(
            data["lastObservedAt"]
        )
    if data.get("packageVulnerabilityDetails") is not None:
        import capo_ecr_public.types.package_vulnerability_details

        out["package_vulnerability_details"] = (
            capo_ecr_public.types.package_vulnerability_details._deserialize_aws_json_1_1(
                data["packageVulnerabilityDetails"]
            )
        )
    if data.get("remediation") is not None:
        import capo_ecr_public.types.remediation

        out["remediation"] = (
            capo_ecr_public.types.remediation._deserialize_aws_json_1_1(
                data["remediation"]
            )
        )
    if data.get("resources") is not None:
        import capo_ecr_public.types.resource_list

        out["resources"] = (
            capo_ecr_public.types.resource_list._deserialize_aws_json_1_1(
                data["resources"]
            )
        )
    if data.get("score") is not None:
        out["score"] = float(data["score"])
    else:
        out["score"] = 0
    if data.get("scoreDetails") is not None:
        import capo_ecr_public.types.score_details

        out["score_details"] = (
            capo_ecr_public.types.score_details._deserialize_aws_json_1_1(
                data["scoreDetails"]
            )
        )
    if data.get("severity") is not None:
        out["severity"] = data["severity"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("updatedAt") is not None:
        import capo_ecr_public.types.date

        out["updated_at"] = capo_ecr_public.types.date._deserialize_aws_json_1_1(
            data["updatedAt"]
        )
    if data.get("fixAvailable") is not None:
        out["fix_available"] = data["fixAvailable"]
    if data.get("exploitAvailable") is not None:
        out["exploit_available"] = data["exploitAvailable"]
    return out
