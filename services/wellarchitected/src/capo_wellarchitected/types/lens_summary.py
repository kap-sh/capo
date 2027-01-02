"""Generated from Smithy shape ``com.amazonaws.wellarchitected#LensSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_wellarchitected.types.aws_account_id
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.lens_arn
    import capo_wellarchitected.types.lens_description
    import capo_wellarchitected.types.lens_name
    import capo_wellarchitected.types.lens_status
    import capo_wellarchitected.types.lens_type
    import capo_wellarchitected.types.lens_version


class LensSummary(TypedDict, closed=True):
    lens_arn: NotRequired["capo_wellarchitected.types.lens_arn.LensArn"]
    """<p>The ARN of the lens.</p>"""
    lens_alias: NotRequired["capo_wellarchitected.types.lens_alias.LensAlias"]
    lens_name: NotRequired["capo_wellarchitected.types.lens_name.LensName"]
    lens_type: NotRequired["capo_wellarchitected.types.lens_type.LensType"]
    """<p>The type of the lens.</p>"""
    description: NotRequired[
        "capo_wellarchitected.types.lens_description.LensDescription"
    ]
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the lens was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the lens was last updated.</p>"""
    lens_version: NotRequired["capo_wellarchitected.types.lens_version.LensVersion"]
    """<p>The version of the lens.</p>"""
    owner: NotRequired["capo_wellarchitected.types.aws_account_id.AwsAccountId"]
    lens_status: NotRequired["capo_wellarchitected.types.lens_status.LensStatus"]
    """<p>The status of the lens.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LensSummary:
    out: LensSummary = {}  # type: ignore[typeddict-item]
    if data.get("LensArn") is not None:
        out["lens_arn"] = data["LensArn"]
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    if data.get("LensName") is not None:
        out["lens_name"] = data["LensName"]
    if data.get("LensType") is not None:
        import capo_wellarchitected.types.lens_type

        out["lens_type"] = capo_wellarchitected.types.lens_type._deserialize_json(
            data["LensType"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreatedAt") is not None:
        import capo_wellarchitected.types._prelude.timestamp

        out["created_at"] = (
            capo_wellarchitected.types._prelude.timestamp._deserialize_json(
                data["CreatedAt"]
            )
        )
    if data.get("UpdatedAt") is not None:
        import capo_wellarchitected.types._prelude.timestamp

        out["updated_at"] = (
            capo_wellarchitected.types._prelude.timestamp._deserialize_json(
                data["UpdatedAt"]
            )
        )
    if data.get("LensVersion") is not None:
        out["lens_version"] = data["LensVersion"]
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    if data.get("LensStatus") is not None:
        import capo_wellarchitected.types.lens_status

        out["lens_status"] = capo_wellarchitected.types.lens_status._deserialize_json(
            data["LensStatus"]
        )
    return out
