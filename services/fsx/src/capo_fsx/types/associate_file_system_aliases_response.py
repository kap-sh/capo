"""Generated from Smithy shape ``com.amazonaws.fsx#AssociateFileSystemAliasesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.aliases


class AssociateFileSystemAliasesResponse(TypedDict, closed=True):
    aliases: NotRequired["capo_fsx.types.aliases.Aliases"]
    """<p>An array of the DNS aliases that Amazon FSx is associating with the file system.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssociateFileSystemAliasesResponse:
    out: AssociateFileSystemAliasesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Aliases") is not None:
        import capo_fsx.types.aliases

        out["aliases"] = capo_fsx.types.aliases._deserialize_aws_json_1_1(
            data["Aliases"]
        )
    return out
