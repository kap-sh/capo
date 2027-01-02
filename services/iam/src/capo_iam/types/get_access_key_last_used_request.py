"""Generated from Smithy shape ``com.amazonaws.iam#GetAccessKeyLastUsedRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.access_key_id_type


class GetAccessKeyLastUsedRequest(TypedDict, closed=True):
    access_key_id: "capo_iam.types.access_key_id_type.accessKeyIdType"
    """<p>The identifier of an access key.</p> <p>This parameter allows (through its <a href="http://wikipedia.org/wiki/regex">regex pattern</a>) a string of characters that can consist of any upper or lowercased letter or digit.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetAccessKeyLastUsedRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}AccessKeyId", str(value["access_key_id"])))
