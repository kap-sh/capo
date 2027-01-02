"""Generated from Smithy shape ``com.amazonaws.redshift#ServerlessIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string


class ServerlessIdentifier(TypedDict, closed=True):
    namespace_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>The unique identifier for the serverless namespace.</p>"""
    workgroup_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>The unique identifier for the workgroup associated with the serverless namespace.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ServerlessIdentifier, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "namespace_identifier" in value:
        pairs.append(
            (f"{key_prefix}NamespaceIdentifier", str(value["namespace_identifier"]))
        )
    if "workgroup_identifier" in value:
        pairs.append(
            (f"{key_prefix}WorkgroupIdentifier", str(value["workgroup_identifier"]))
        )
