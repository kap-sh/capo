"""Generated from Smithy shape ``com.amazonaws.quicksight#NamespaceInfoV2``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.identity_store
    import capo_quicksight.types.namespace
    import capo_quicksight.types.namespace_error
    import capo_quicksight.types.namespace_status
    import capo_quicksight.types.string


class NamespaceInfoV2(TypedDict, closed=True):
    name: NotRequired["capo_quicksight.types.namespace.Namespace"]
    """<p>The name of the error.</p>"""
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The namespace ARN.</p>"""
    capacity_region: NotRequired["capo_quicksight.types.string.String"]
    """<p>The namespace Amazon Web Services Region.</p>"""
    creation_status: NotRequired[
        "capo_quicksight.types.namespace_status.NamespaceStatus"
    ]
    """<p>The creation status of a namespace that is not yet completely created.</p>"""
    identity_store: NotRequired["capo_quicksight.types.identity_store.IdentityStore"]
    """<p>The identity store used for the namespace.</p>"""
    namespace_error: NotRequired["capo_quicksight.types.namespace_error.NamespaceError"]
    """<p>An error that occurred when the namespace was created.</p>"""
    iam_identity_center_application_arn: NotRequired[
        "capo_quicksight.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) for the IAM Identity Center application.</p>"""
    iam_identity_center_instance_arn: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Resource Name (ARN) for the IAM Identity Center instance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NamespaceInfoV2:
    out: NamespaceInfoV2 = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("CapacityRegion") is not None:
        out["capacity_region"] = data["CapacityRegion"]
    if data.get("CreationStatus") is not None:
        import capo_quicksight.types.namespace_status

        out["creation_status"] = (
            capo_quicksight.types.namespace_status._deserialize_json(
                data["CreationStatus"]
            )
        )
    if data.get("IdentityStore") is not None:
        import capo_quicksight.types.identity_store

        out["identity_store"] = capo_quicksight.types.identity_store._deserialize_json(
            data["IdentityStore"]
        )
    if data.get("NamespaceError") is not None:
        import capo_quicksight.types.namespace_error

        out["namespace_error"] = (
            capo_quicksight.types.namespace_error._deserialize_json(
                data["NamespaceError"]
            )
        )
    if data.get("IamIdentityCenterApplicationArn") is not None:
        out["iam_identity_center_application_arn"] = data[
            "IamIdentityCenterApplicationArn"
        ]
    if data.get("IamIdentityCenterInstanceArn") is not None:
        out["iam_identity_center_instance_arn"] = data["IamIdentityCenterInstanceArn"]
    return out
