"""Generated from Smithy shape ``com.amazonaws.s3tables#StorageLensAwsOrg``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.aws_org_arn


class StorageLensAwsOrg(TypedDict, closed=True):
    arn: NotRequired["capo_s3tables.types.aws_org_arn.AwsOrgARN"]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services organization that your account belongs to, such as <code>arn:aws:organizations::111122223333:organization/o-exampleorgid</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StorageLensAwsOrg) -> dict:
    out: dict = {}
    if "arn" in value:
        out["arn"] = value["arn"]
    return out


def _deserialize_json(data: dict) -> StorageLensAwsOrg:
    out: StorageLensAwsOrg = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
