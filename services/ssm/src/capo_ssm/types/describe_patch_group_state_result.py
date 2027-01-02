"""Generated from Smithy shape ``com.amazonaws.ssm#DescribePatchGroupStateResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.instances_count
    import capo_ssm.types.integer


class DescribePatchGroupStateResult(TypedDict, closed=True):
    instances: "capo_ssm.types.integer.Integer"
    """<p>The number of managed nodes in the patch group.</p>"""
    instances_with_installed_patches: "capo_ssm.types.integer.Integer"
    """<p>The number of managed nodes with installed patches.</p>"""
    instances_with_installed_other_patches: "capo_ssm.types.integer.Integer"
    """<p>The number of managed nodes with patches installed that aren't defined in the patch baseline.</p>"""
    instances_with_installed_pending_reboot_patches: NotRequired[
        "capo_ssm.types.instances_count.InstancesCount"
    ]
    """<p>The number of managed nodes with patches installed by Patch Manager that haven't been rebooted after the patch installation. The status of these managed nodes is <code>NON_COMPLIANT</code>.</p>"""
    instances_with_installed_rejected_patches: NotRequired[
        "capo_ssm.types.instances_count.InstancesCount"
    ]
    """<p>The number of managed nodes with patches installed that are specified in a <code>RejectedPatches</code> list. Patches with a status of <code>INSTALLED_REJECTED</code> were typically installed before they were added to a <code>RejectedPatches</code> list.</p> <note> <p>If <code>ALLOW_AS_DEPENDENCY</code> is the specified option for <code>RejectedPatchesAction</code>, the value of <code>InstancesWithInstalledRejectedPatches</code> will always be <code>0</code> (zero).</p> </note>"""
    instances_with_missing_patches: "capo_ssm.types.integer.Integer"
    """<p>The number of managed nodes with missing patches from the patch baseline.</p>"""
    instances_with_failed_patches: "capo_ssm.types.integer.Integer"
    """<p>The number of managed nodes with patches from the patch baseline that failed to install.</p>"""
    instances_with_not_applicable_patches: "capo_ssm.types.integer.Integer"
    """<p>The number of managed nodes with patches that aren't applicable.</p>"""
    instances_with_unreported_not_applicable_patches: NotRequired[
        "capo_ssm.types.integer.Integer"
    ]
    """<p>The number of managed nodes with <code>NotApplicable</code> patches beyond the supported limit, which aren't reported by name to Inventory. Inventory is a tool in Amazon Web Services Systems Manager.</p>"""
    instances_with_critical_non_compliant_patches: NotRequired[
        "capo_ssm.types.instances_count.InstancesCount"
    ]
    """<p>The number of managed nodes where patches that are specified as <code>Critical</code> for compliance reporting in the patch baseline aren't installed. These patches might be missing, have failed installation, were rejected, or were installed but awaiting a required managed node reboot. The status of these managed nodes is <code>NON_COMPLIANT</code>.</p>"""
    instances_with_security_non_compliant_patches: NotRequired[
        "capo_ssm.types.instances_count.InstancesCount"
    ]
    """<p>The number of managed nodes where patches that are specified as <code>Security</code> in a patch advisory aren't installed. These patches might be missing, have failed installation, were rejected, or were installed but awaiting a required managed node reboot. The status of these managed nodes is <code>NON_COMPLIANT</code>.</p>"""
    instances_with_other_non_compliant_patches: NotRequired[
        "capo_ssm.types.instances_count.InstancesCount"
    ]
    """<p>The number of managed nodes with patches installed that are specified as other than <code>Critical</code> or <code>Security</code> but aren't compliant with the patch baseline. The status of these managed nodes is <code>NON_COMPLIANT</code>.</p>"""
    instances_with_available_security_updates: NotRequired[
        "capo_ssm.types.integer.Integer"
    ]
    """<p>The number of managed nodes for which security-related patches are available but not approved because because they didn't meet the patch baseline requirements. For example, an updated version of a patch might have been released before the specified auto-approval period was over.</p> <p>Applies to Windows Server managed nodes only.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribePatchGroupStateResult:
    out: DescribePatchGroupStateResult = {}  # type: ignore[typeddict-item]
    if data.get("Instances") is not None:
        out["instances"] = data["Instances"]
    else:
        out["instances"] = 0
    if data.get("InstancesWithInstalledPatches") is not None:
        out["instances_with_installed_patches"] = data["InstancesWithInstalledPatches"]
    else:
        out["instances_with_installed_patches"] = 0
    if data.get("InstancesWithInstalledOtherPatches") is not None:
        out["instances_with_installed_other_patches"] = data[
            "InstancesWithInstalledOtherPatches"
        ]
    else:
        out["instances_with_installed_other_patches"] = 0
    if data.get("InstancesWithInstalledPendingRebootPatches") is not None:
        out["instances_with_installed_pending_reboot_patches"] = data[
            "InstancesWithInstalledPendingRebootPatches"
        ]
    if data.get("InstancesWithInstalledRejectedPatches") is not None:
        out["instances_with_installed_rejected_patches"] = data[
            "InstancesWithInstalledRejectedPatches"
        ]
    if data.get("InstancesWithMissingPatches") is not None:
        out["instances_with_missing_patches"] = data["InstancesWithMissingPatches"]
    else:
        out["instances_with_missing_patches"] = 0
    if data.get("InstancesWithFailedPatches") is not None:
        out["instances_with_failed_patches"] = data["InstancesWithFailedPatches"]
    else:
        out["instances_with_failed_patches"] = 0
    if data.get("InstancesWithNotApplicablePatches") is not None:
        out["instances_with_not_applicable_patches"] = data[
            "InstancesWithNotApplicablePatches"
        ]
    else:
        out["instances_with_not_applicable_patches"] = 0
    if data.get("InstancesWithUnreportedNotApplicablePatches") is not None:
        out["instances_with_unreported_not_applicable_patches"] = data[
            "InstancesWithUnreportedNotApplicablePatches"
        ]
    if data.get("InstancesWithCriticalNonCompliantPatches") is not None:
        out["instances_with_critical_non_compliant_patches"] = data[
            "InstancesWithCriticalNonCompliantPatches"
        ]
    if data.get("InstancesWithSecurityNonCompliantPatches") is not None:
        out["instances_with_security_non_compliant_patches"] = data[
            "InstancesWithSecurityNonCompliantPatches"
        ]
    if data.get("InstancesWithOtherNonCompliantPatches") is not None:
        out["instances_with_other_non_compliant_patches"] = data[
            "InstancesWithOtherNonCompliantPatches"
        ]
    if data.get("InstancesWithAvailableSecurityUpdates") is not None:
        out["instances_with_available_security_updates"] = data[
            "InstancesWithAvailableSecurityUpdates"
        ]
    return out
